/*
  Gogo Design System: options panel mock renderer.

  Draws AceConfig-3.0 option tables the way AceConfigDialog draws them in the
  Blizzard Options/Settings interface, so a wireframe is written the way the
  Lua is:

    GO.page(host, group, options)       one AceConfig group → one panel page
    GO.settings(host, tree, options)    the Settings window: category tree + page

  A group is an AceConfig table: { type = "group", name, args, childGroups }.
  Every arg takes AceConfig's own keys:
    type      header, description, toggle, select, range, input, execute,
              color, multiselect, group
    name, desc, order, width, hidden, disabled, get, set, func, values,
    sorting, min, max, step, isPercent, fontSize, image, multiline,
    dialogControl, inline, childGroups, confirm, confirmText
  name, desc, hidden, disabled and values may be functions, called with info
  (the path of arg keys, as AceConfig passes it). get(info) and set(info, v)
  read and write; func(info) runs an execute. After a set or func the page
  redraws, the way ns.RefreshSettings() repaints every panel.

  Mock-only keys, never in the Lua:
    c         the component a widget belongs to, for the overlay
    itemLink  on an input with an _ItemLink dialogControl: the drawn link (HTML)

  Widths are AceConfigDialog's: 170 points per unit, "half" 85, "normal" 170,
  "double" 340, "full" the row. Headers, descriptions and inline groups default
  to full; everything else to normal.

  GO.kit mirrors Options-Kit's helpers (Design System/Options Panels/
  Options-Kit.md → API) with the same names and arguments, so a Proposed page is
  written with the calls the add-on will make.

  Load after menu-mock.js and menu-mock.css (palette, paint, icon, tooltip).
  Text is trusted HTML written by the page author, never player input.
*/
(function () {
	"use strict";

	var GG = window.GG;
	var UNIT = 170;
	var GRID = {
		UNIT: UNIT,
		ROW: 3.4, // ns.OPTIONS_ROW_WIDTH
		LABEL: 2.1, // ns.OPTIONS_LABEL_WIDTH
		CONTROL: 1.3, // ns.OPTIONS_CONTROL_WIDTH
		REMOVE: 0.25, // ns.OPTIONS_REMOVE_ICON_WIDTH
		SUB_INDENT: 0.115, // ns.OPTIONS_SUB_INDENT_WIDTH
	};

	function call(v, info) {
		return typeof v === "function" ? v(info) : v;
	}

	function sortedArgs(args) {
		return Object.keys(args || {})
			.map(function (key) {
				return { key: key, opt: args[key] };
			})
			.filter(function (e) {
				return e.opt;
			})
			.sort(function (a, b) {
				var oa = a.opt.order == null ? 100 : a.opt.order;
				var ob = b.opt.order == null ? 100 : b.opt.order;
				if (oa !== ob) return oa - ob;
				return a.key < b.key ? -1 : a.key > b.key ? 1 : 0;
			});
	}

	function widthOf(opt) {
		var w = opt.width;
		var fullByDefault = opt.type === "header" || opt.type === "description" || (opt.type === "group" && opt.inline);
		if (w === "full" || (w == null && fullByDefault)) return null;
		if (typeof w === "number") return w * UNIT;
		if (w === "double") return 2 * UNIT;
		if (w === "half") return UNIT / 2;
		return UNIT;
	}

	// ------------------------------------------------------------------------
	// AceConfigDialog's tooltip: the option's name in gold, its desc in white
	// ------------------------------------------------------------------------
	var tip = null;
	function showTip(el, title, body) {
		hideTip();
		if (!title && !body) return;
		tip = document.createElement("div");
		tip.className = "gg go-tip";
		document.body.appendChild(tip);
		var lines = [];
		if (title) lines.push({ l: title, lc: "TITLE", wrap: true });
		if (body) lines.push({ l: body, lc: "BODY", wrap: true });
		var box = GG.tooltip(tip, lines);
		box.style.maxWidth = "288px";
		var r = el.getBoundingClientRect();
		var left = window.scrollX + r.left + Math.min(r.width, 160) + 8;
		left = Math.min(left, window.scrollX + document.documentElement.clientWidth - box.offsetWidth - 8);
		tip.style.left = Math.max(8, left) + "px";
		tip.style.top = window.scrollY + r.bottom + 4 + "px";
	}
	function hideTip() {
		if (tip) tip.remove();
		tip = null;
	}
	function hover(el, opt, info, name) {
		var desc = call(opt.desc, info);
		if (!desc && !opt.tip) return;
		el.addEventListener("mouseenter", function () {
			showTip(el, name, desc);
		});
		el.addEventListener("mouseleave", hideTip);
	}

	// ------------------------------------------------------------------------
	// Confirm: AceConfigDialog asks through a StaticPopup with Accept and
	// Cancel. Drawn in the page, since a sandboxed viewer refuses confirm().
	// ------------------------------------------------------------------------
	function ask(anchor, text, yes) {
		document.querySelectorAll(".go-popup").forEach(function (p) { p.remove(); });
		var pop = document.createElement("div");
		pop.className = "gg go-popup";
		pop.setAttribute("role", "dialog");
		pop.innerHTML = '<p></p><div><button type="button" class="go-execute">Accept</button><button type="button" class="go-execute">Cancel</button></div>';
		pop.querySelector("p").innerHTML = text || "Are you sure?";
		var buttons = pop.querySelectorAll("button");
		buttons[0].addEventListener("click", function () { pop.remove(); yes(); });
		buttons[1].addEventListener("click", function () { pop.remove(); });
		document.body.appendChild(pop);
		var r = anchor.getBoundingClientRect();
		var left = Math.min(window.scrollX + r.left, window.scrollX + document.documentElement.clientWidth - pop.offsetWidth - 8);
		pop.style.left = Math.max(8, left) + "px";
		pop.style.top = window.scrollY + r.bottom + 6 + "px";
		buttons[1].focus();
	}

	// ------------------------------------------------------------------------
	// Widgets
	// ------------------------------------------------------------------------
	function cap(text) {
		return text ? '<span class="go-cap">' + text + "</span>" : "";
	}

	function closeMenus(except) {
		document.querySelectorAll(".go-menu").forEach(function (m) {
			if (m !== except) m.remove();
		});
	}
	document.addEventListener("click", function (e) {
		if (!e.target.closest(".go-select, .go-menu")) closeMenus();
	});

	function widget(opt, info, ctx) {
		var name = call(opt.name, info);
		name = name == null ? "" : String(name);
		var disabled = !!call(opt.disabled, info);
		var w = document.createElement("div");
		w.className = "go-w";
		var px = widthOf(opt);
		if (px == null) w.classList.add("full");
		else w.style.flex = "0 1 " + px + "px"; // shrinks only where the board is narrower than the game's pane
		if (disabled) w.classList.add("disabled");
		if (opt.c) w.dataset.c = opt.c;
		var get = function () {
			return opt.get ? opt.get(info) : undefined;
		};
		var set = function (v) {
			if (disabled) return;
			if (opt.set) opt.set(info, v);
			ctx.redraw();
		};

		switch (opt.type) {
			case "header": {
				var h = document.createElement("div");
				h.className = "go-header" + (name ? "" : " bare");
				h.innerHTML = name ? "<span>" + name + "</span>" : "";
				w.appendChild(h);
				break;
			}
			case "description": {
				var d = document.createElement("div");
				var blank = !name.trim() && !opt.image;
				d.className = "go-desc" + (opt.fontSize === "small" ? " small" : opt.fontSize === "large" ? " large" : "") + (blank ? " blank" : "");
				d.innerHTML = (opt.image ? '<span class="go-img">' + call(opt.image, info) + "</span>" : "") + (blank ? "" : name);
				w.appendChild(d);
				break;
			}
			case "toggle": {
				var t = document.createElement("div");
				var on = !!get();
				t.className = "go-toggle" + (on ? " on" : "") + (disabled ? " disabled" : "");
				t.tabIndex = disabled ? -1 : 0;
				t.setAttribute("role", "checkbox");
				t.setAttribute("aria-checked", String(on));
				t.innerHTML = '<span class="go-box"></span><span class="go-label">' + name + "</span>";
				var flip = function () {
					if (disabled) return;
					if (opt.confirm && on) {
						ask(t, call(opt.confirmText, info), function () { set(false); });
						return;
					}
					set(!on);
				};
				t.addEventListener("click", flip);
				t.addEventListener("keydown", function (e) {
					if (e.key === " " || e.key === "Enter") {
						e.preventDefault();
						flip();
					}
				});
				hover(t, opt, info, name);
				w.appendChild(t);
				break;
			}
			case "select": {
				var values = call(opt.values, info) || {};
				var order = opt.sorting ? call(opt.sorting, info) : Object.keys(values);
				w.innerHTML = cap(name);
				var s = document.createElement("div");
				s.className = "go-select";
				s.tabIndex = disabled ? -1 : 0;
				s.innerHTML = "<span>" + (values[get()] != null ? values[get()] : "") + "</span>";
				s.addEventListener("click", function (e) {
					e.stopPropagation();
					if (disabled) return;
					var open = w.querySelector(".go-menu");
					closeMenus();
					if (open) return;
					var m = document.createElement("div");
					m.className = "go-menu gg";
					order.forEach(function (k) {
						var b = document.createElement("button");
						b.type = "button";
						b.setAttribute("aria-checked", String(String(k) === String(get())));
						b.innerHTML = values[k];
						b.addEventListener("click", function (ev) {
							ev.stopPropagation();
							closeMenus();
							set(k);
						});
						m.appendChild(b);
					});
					m.style.top = s.offsetTop + s.offsetHeight + 2 + "px";
					w.appendChild(m);
				});
				hover(s, opt, info, name);
				w.appendChild(s);
				break;
			}
			case "range": {
				var min = opt.min == null ? 0 : opt.min;
				var max = opt.max == null ? 100 : opt.max;
				var v = Number(get());
				if (isNaN(v)) v = min;
				var pct = max > min ? ((v - min) / (max - min)) * 100 : 0;
				var fmt = function (n) {
					return opt.isPercent ? Math.round(n * 100) + "%" : String(n);
				};
				w.classList.add("go-range");
				w.innerHTML =
					cap(name) +
					'<div class="go-slider"><i style="left:' + pct + '%"></i></div>' +
					'<div class="go-range-foot"><span>' + fmt(min) + "</span><b>" + fmt(v) + "</b><span>" + fmt(max) + "</span></div>";
				var bar = w.querySelector(".go-slider");
				bar.addEventListener("click", function (e) {
					if (disabled) return;
					var r = bar.getBoundingClientRect();
					var step = opt.step || (opt.isPercent ? 0.01 : 1);
					var raw = min + ((e.clientX - r.left) / r.width) * (max - min);
					var snapped = Math.round(raw / step) * step;
					set(Math.max(min, Math.min(max, Number(snapped.toFixed(4)))));
				});
				hover(bar, opt, info, name);
				break;
			}
			case "input": {
				var text = get();
				if (opt.dialogControl && /_ItemLink$/.test(opt.dialogControl)) {
					var link = document.createElement("div");
					link.className = "go-itemlink";
					link.innerHTML = call(opt.itemLink, info) || text || "";
					hover(link, opt, info, name);
					w.appendChild(link);
					break;
				}
				w.innerHTML = cap(name);
				var box = document.createElement("div");
				var empty = text == null || text === "";
				box.className = "go-input" + (opt.multiline ? " multi" : "") + (empty ? " placeholder" : "");
				box.innerHTML = empty ? opt.placeholder || "" : String(text);
				hover(box, opt, info, name);
				w.appendChild(box);
				break;
			}
			case "execute": {
				var b = document.createElement("button");
				b.type = "button";
				b.className = "go-execute" + (opt.image ? " icon" + (opt.image === "speaker" ? " speaker" : "") : "");
				b.innerHTML = opt.image ? "" : name;
				b.setAttribute("aria-label", name || call(opt.desc, info) || "button");
				b.addEventListener("click", function () {
					if (disabled) return;
					var run = function () {
						if (opt.func) opt.func(info);
						ctx.redraw();
					};
					if (opt.confirm) ask(b, call(opt.confirmText, info), run);
					else run();
				});
				hover(b, opt, info, name || call(opt.desc, info));
				w.appendChild(b);
				break;
			}
			case "color": {
				var c = get();
				var hexColor = Array.isArray(c)
					? "#" + c.slice(0, 3).map(function (x) {
							return ("0" + Math.round(x * 255).toString(16)).slice(-2);
						}).join("")
					: "#" + (c || "FFFFFF");
				var cw = document.createElement("div");
				cw.className = "go-color";
				cw.innerHTML = '<span class="go-swatch" style="background:' + hexColor + '"></span><span>' + name + "</span>";
				hover(cw, opt, info, name);
				w.appendChild(cw);
				break;
			}
			case "multiselect": {
				var mv = call(opt.values, info) || {};
				w.innerHTML = cap(name);
				var flow = document.createElement("div");
				flow.className = "go-flow";
				flow.style.width = "auto";
				Object.keys(mv).forEach(function (k) {
					var on = !!(opt.get && opt.get(info, k));
					var cell = document.createElement("div");
					cell.className = "go-w";
					cell.style.flex = "0 0 " + UNIT + "px";
					cell.innerHTML = '<div class="go-toggle' + (on ? " on" : "") + '" tabindex="0"><span class="go-box"></span><span class="go-label">' + mv[k] + "</span></div>";
					cell.firstChild.addEventListener("click", function () {
						if (disabled) return;
						if (opt.set) opt.set(info, k, !on);
						ctx.redraw();
					});
					flow.appendChild(cell);
				});
				w.appendChild(flow);
				break;
			}
			case "group": {
				w.appendChild(group(opt, info, ctx, false));
				break;
			}
			default:
				w.textContent = "[" + opt.type + "]";
		}
		return w;
	}

	// A group's args, flowed in rows. Inline groups draw a titled box; the
	// rest follow the group's childGroups, as AceConfigDialog does: "tree" a
	// list on the left with the chosen group's page beside it, "select" a
	// dropdown above it, "tab" (or unset) tabs across the top. noSub leaves the
	// child groups out, for a tree node whose children sit under it in the list.
	function flowArgs(groupOpt, info, ctx, noSub) {
		var flow = document.createElement("div");
		flow.className = "go-flow";
		var sub = [];
		sortedArgs(groupOpt.args).forEach(function (e) {
			var childInfo = info.concat([e.key]);
			if (call(e.opt.hidden, childInfo)) return;
			if (e.opt.type === "group" && !e.opt.inline) {
				sub.push(e);
				return;
			}
			flow.appendChild(widget(e.opt, childInfo, ctx));
		});
		if (sub.length && !noSub) {
			var full = document.createElement("div");
			full.className = "go-w full";
			var kind = groupOpt.childGroups;
			if (kind === "tree") full.appendChild(treeGroup(sub, info, ctx));
			else if (kind === "select") full.appendChild(selectGroup(sub, info, ctx));
			else full.appendChild(tabs(groupOpt, sub, info, ctx));
			flow.appendChild(full);
		}
		return flow;
	}

	// childGroups "tree": AceGUI's TreeGroup. A child group that is itself a
	// tree lists its own children under it, indented, as AceConfigDialog does.
	function treeGroup(sub, info, ctx) {
		var key = info.join(".") || "_root";
		var rows = [];
		(function walk(list, path, depth) {
			list.forEach(function (e) {
				var p = path.concat([e.key]);
				rows.push({ e: e, path: p, depth: depth });
				if (e.opt.childGroups !== "tree") return;
				var kids = sortedArgs(e.opt.args).filter(function (c) {
					return c.opt.type === "group" && !c.opt.inline && !call(c.opt.hidden, info.concat(p, [c.key]));
				});
				walk(kids, p, depth + 1);
			});
		})(sub, [], 0);
		var chosen = ctx.tabs[key];
		var picked = rows.filter(function (r) { return r.path.join(".") === chosen; })[0] || rows[0];
		var wrap = document.createElement("div");
		wrap.className = "go-treegroup";
		var list = document.createElement("div");
		list.className = "go-treelist";
		rows.forEach(function (r) {
			var b = document.createElement("button");
			b.type = "button";
			b.className = "depth" + Math.min(r.depth, 3);
			if (r === picked) b.setAttribute("aria-current", "true");
			b.innerHTML = call(r.e.opt.name, info.concat(r.path));
			b.addEventListener("click", function () {
				ctx.tabs[key] = r.path.join(".");
				ctx.redraw();
			});
			list.appendChild(b);
		});
		var body = document.createElement("div");
		body.className = "go-treebody";
		body.appendChild(flowArgs(picked.e.opt, info.concat(picked.path), ctx, picked.e.opt.childGroups === "tree"));
		wrap.appendChild(list);
		wrap.appendChild(body);
		return wrap;
	}

	// childGroups "select": AceGUI's DropdownGroup, a dropdown over the chosen
	// group's page.
	function selectGroup(sub, info, ctx) {
		var key = info.join(".") || "_root";
		var chosen = ctx.tabs[key];
		var picked = sub.filter(function (e) { return e.key === chosen; })[0] || sub[0];
		var wrap = document.createElement("div");
		wrap.className = "go-dropgroup";
		var pick = document.createElement("div");
		pick.className = "go-w go-droppick";
		var s = document.createElement("div");
		s.className = "go-select";
		s.tabIndex = 0;
		s.innerHTML = "<span>" + call(picked.opt.name, info.concat([picked.key])) + "</span>";
		s.addEventListener("click", function (ev) {
			ev.stopPropagation();
			var open = pick.querySelector(".go-menu");
			closeMenus();
			if (open) return;
			var m = document.createElement("div");
			m.className = "go-menu gg";
			sub.forEach(function (e) {
				var b = document.createElement("button");
				b.type = "button";
				b.setAttribute("aria-checked", String(e === picked));
				b.innerHTML = call(e.opt.name, info.concat([e.key]));
				b.addEventListener("click", function (x) {
					x.stopPropagation();
					closeMenus();
					ctx.tabs[key] = e.key;
					ctx.redraw();
				});
				m.appendChild(b);
			});
			m.style.top = s.offsetTop + s.offsetHeight + 2 + "px";
			pick.appendChild(m);
		});
		pick.appendChild(s);
		var body = document.createElement("div");
		body.className = "go-dropbody";
		body.appendChild(flowArgs(picked.opt, info.concat([picked.key]), ctx));
		wrap.appendChild(pick);
		wrap.appendChild(body);
		return wrap;
	}

	function group(opt, info, ctx) {
		var name = call(opt.name, info) || "";
		var g = document.createElement("div");
		g.className = "go-group" + (name ? "" : " bare");
		if (name) g.innerHTML = '<span class="go-group-title">' + name + "</span>";
		var box = document.createElement("div");
		box.className = "go-group-box";
		box.appendChild(flowArgs(opt, info, ctx));
		g.appendChild(box);
		return g;
	}

	function tabs(parent, sub, info, ctx) {
		var key = info.join(".") || "_root";
		var chosen = ctx.tabs[key];
		if (!sub.some(function (e) { return e.key === chosen; })) chosen = sub[0].key;
		var wrap = document.createElement("div");
		wrap.className = "go-tabs";
		var bar = document.createElement("div");
		bar.className = "go-tabbar";
		bar.setAttribute("role", "tablist");
		sub.forEach(function (e) {
			var b = document.createElement("button");
			b.type = "button";
			b.setAttribute("role", "tab");
			b.setAttribute("aria-selected", String(e.key === chosen));
			b.innerHTML = call(e.opt.name, info.concat([e.key]));
			b.addEventListener("click", function () {
				ctx.tabs[key] = e.key;
				ctx.redraw();
			});
			bar.appendChild(b);
		});
		var body = document.createElement("div");
		body.className = "go-tabbody";
		var picked = sub.filter(function (e) { return e.key === chosen; })[0];
		body.appendChild(flowArgs(picked.opt, info.concat([picked.key]), ctx));
		wrap.appendChild(bar);
		wrap.appendChild(body);
		return wrap;
	}

	// ------------------------------------------------------------------------
	// GO.page: one panel. group may be a table or a function returning one (a
	// panel registered as its builder, rebuilt on every repaint).
	// options: { title (defaults to the group's name), flat (no max height) }
	// ------------------------------------------------------------------------
	function page(host, groupOrBuilder, options) {
		options = options || {};
		var ctx = { tabs: {}, redraw: null };
		var el = document.createElement("div");
		el.className = "go-page" + (options.flat ? " flat" : "");
		host.appendChild(el);
		ctx.redraw = function () {
			hideTip();
			var g = typeof groupOrBuilder === "function" ? groupOrBuilder() : groupOrBuilder;
			var scroll = el.scrollTop;
			el.innerHTML = "";
			var title = options.title != null ? options.title : call(g.name, []);
			if (title) {
				var t = document.createElement("div");
				t.className = "go-title";
				t.innerHTML = title;
				el.appendChild(t);
			}
			el.appendChild(flowArgs(g, [], ctx));
			el.scrollTop = scroll;
			if (options.onDraw) options.onDraw();
		};
		ctx.redraw();
		return ctx;
	}

	// ------------------------------------------------------------------------
	// GO.settings: the Settings window. tree is a list of panels in
	// AddToBlizOptions order: { label, build, children: [...] }, where build
	// returns the panel's group (or is the group). The first is the root panel,
	// listed under the add-on's name. options: { selected: path like "0.2.1",
	// onSelect(path), refreshAll } — refreshAll is set to a function that
	// redraws the open page, for callers wiring several surfaces together.
	// ------------------------------------------------------------------------
	function settings(host, tree, options) {
		options = options || {};
		var win = document.createElement("div");
		win.className = "go-settings";
		var nav = document.createElement("nav");
		nav.className = "go-tree";
		nav.setAttribute("aria-label", "Settings categories");
		var pane = document.createElement("div");
		win.appendChild(nav);
		win.appendChild(pane);
		host.appendChild(win);

		var flat = [];
		(function walk(list, depth, prefix) {
			list.forEach(function (node, i) {
				var path = prefix ? prefix + "." + i : String(i);
				// The add-on's root panel is the top entry; every other panel is its child.
				var d = depth === 0 && i > 0 ? 1 : depth;
				flat.push({ node: node, depth: d, path: path });
				if (node.children) walk(node.children, d + 1, path);
			});
		})(tree, 0, "");

		var selected = options.selected || "0";
		var current = null;
		function draw() {
			nav.innerHTML = "";
			flat.forEach(function (f) {
				var b = document.createElement("button");
				b.type = "button";
				b.className = "depth" + f.depth + (f.path === "0" ? " addon" : "");
				b.innerHTML = f.node.label;
				b.title = String(f.node.label).replace(/<[^>]+>/g, "");
				b.setAttribute("aria-current", String(f.path === selected));
				b.addEventListener("click", function () {
					selected = f.path;
					if (options.onSelect) options.onSelect(f.path);
					draw();
				});
				nav.appendChild(b);
			});
			pane.innerHTML = "";
			var hit = flat.filter(function (f) { return f.path === selected; })[0] || flat[0];
			var build = hit.node.build;
			current = page(pane, typeof build === "function" ? build : function () { return build; }, { title: hit.node.title });
		}
		draw();
		return {
			redraw: function () {
				if (current) current.redraw();
			},
			select: function (path) {
				selected = path;
				draw();
			},
		};
	}

	// ------------------------------------------------------------------------
	// GO.kit: Options-Kit's helpers, same names and arguments as the Lua
	// (Options-Kit.md → API). Each returns an AceConfig table.
	// ------------------------------------------------------------------------
	var P = GG.PALETTE;
	function color(key, text) {
		return '<span style="color:#' + (P[key] || key) + '">' + text + "</span>";
	}
	// Each mirrors the Lua call of the same name: same arguments, same order,
	// same table back. Settings come from the board's own state, so Get / Set
	// take getter and setter functions instead of a store and a path.
	var GRID_PAIR = (GRID.ROW - 0.2) / 2;
	function row(order, hidden, cells, c) {
		var args = {};
		cells.forEach(function (cell, i) {
			if (!cell) return;
			cell.order = i + 1;
			args["cell" + (i + 1)] = cell;
		});
		return { type: "group", name: "", inline: true, order: order, hidden: hidden, args: args, c: c };
	}
	var kit = {
		GRID: GRID,
		Color: color,
		Header: function (text, order, hidden) {
			return { type: "header", name: color("TITLE", text), order: order, hidden: hidden };
		},
		Desc: function (text, order, hidden) {
			return { type: "description", name: text, fontSize: "medium", order: order, hidden: hidden };
		},
		Spacer: function (order, hidden) {
			return { type: "description", name: " ", order: order, hidden: hidden };
		},
		// Writes spacer, header, spacer[, desc, spacer] into args; returns the next order.
		Section: function (args, keyPrefix, order, title, description, hidden) {
			args[keyPrefix + "Space0"] = kit.Spacer(order, hidden);
			args[keyPrefix + "Header"] = kit.Header(title, order + 0.1, hidden);
			args[keyPrefix + "Space1"] = kit.Spacer(order + 0.2, hidden);
			if (description) {
				args[keyPrefix + "Desc"] = kit.Desc(description, order + 0.3, hidden);
				args[keyPrefix + "Space2"] = kit.Spacer(order + 0.4, hidden);
			}
			return order + 1;
		},
		Label: function (text, order, width, desc) {
			return { type: "description", name: text, desc: desc, fontSize: "medium", width: width || GRID.LABEL, order: order };
		},
		SubLabel: function (text) {
			return color("HELP", text);
		},
		Row: function (order, hidden, cells) {
			return row(order, hidden, cells, "row");
		},
		SubRow: function (order, hidden, cells) {
			var r = row(order, hidden, cells, "sub");
			r.args.indent = { type: "description", name: " ", width: GRID.SUB_INDENT, order: 0 };
			return r;
		},
		Helper: function (order, hidden, text) {
			return row(order, hidden, [kit.Label(" ", null, GRID.LABEL), kit.Label(color("HELP", text), null, GRID.CONTROL)], "row");
		},
		LabelRow: function (order, hidden, caption, control, desc, helper) {
			control.name = "";
			control.width = GRID.CONTROL;
			var r = row(helper ? 1 : order, helper ? null : hidden, [kit.Label(caption, null, GRID.LABEL, desc || control.desc), control], "row");
			if (!helper) return r;
			return { type: "group", name: "", inline: true, order: order, hidden: hidden, args: { row: r, helper: kit.Helper(2, null, helper) }, c: "row" };
		},
		// Field sets one under the other, a spacer between each.
		FieldSets: function (order, hidden, sets) {
			var args = {};
			sets.forEach(function (set, i) {
				if (i > 0) args["space" + i] = kit.Spacer(i * 2);
				set.order = i * 2 + 1;
				args["set" + i] = set;
			});
			return { type: "group", name: "", inline: true, order: order, hidden: hidden, args: args };
		},
		SubLabelRow: function (order, hidden, caption, control, desc) {
			control.name = "";
			control.width = GRID.CONTROL;
			return kit.SubRow(order, hidden, [kit.Label(kit.SubLabel(caption), null, GRID.LABEL - GRID.SUB_INDENT, desc || control.desc), control]);
		},
		SubToggleRow: function (order, hidden, toggle) {
			toggle.name = kit.SubLabel(toggle.name);
			toggle.width = GRID.ROW - GRID.SUB_INDENT - 0.2;
			return kit.SubRow(order, hidden, [toggle]);
		},
		Pairs: function (order, hidden, toggles) {
			var args = {};
			for (var i = 0; i < toggles.length; i += 2) {
				[toggles[i], toggles[i + 1]].forEach(function (t) {
					if (t) t.width = GRID_PAIR;
				});
				args["pair" + (i / 2 + 1)] = row(i / 2 + 1, null, [toggles[i], toggles[i + 1]]);
			}
			return { type: "group", name: "", inline: true, order: order, hidden: hidden, args: args, c: "feature" };
		},
		// A switch with its one setting beside it and a speaker past the end; both
		// leave while it's off. The mock always fits the caption (the Lua measures).
		ToggleRow: function (order, toggle, extras) {
			extras = extras || {};
			var off = function () {
				return !toggle.get();
			};
			var args = { toggle: toggle };
			toggle.order = 1;
			if (!extras.control && !extras.preview) {
				toggle.width = "full";
			} else {
				toggle.width = GRID.LABEL;
				if (extras.control) {
					extras.control.name = "";
					extras.control.width = GRID.CONTROL;
					extras.control.order = 2;
					extras.control.hidden = off;
					args.control = extras.control;
				} else {
					args.controlSpace = { type: "description", name: " ", width: GRID.CONTROL, order: 2, hidden: off };
				}
				if (extras.preview) {
					extras.preview.order = 3;
					extras.preview.hidden = off;
					args.preview = extras.preview;
				}
			}
			if (extras.helper) args.helper = kit.Helper(4, off, extras.helper);
			return { type: "group", name: "", inline: true, order: order, hidden: extras.hidden, args: args, c: "row" };
		},
		SoundPreview: function (play) {
			return { type: "execute", name: "", desc: "Play this sound now, whether or not the sound is turned on.", image: "speaker", width: 0.15, func: play || function () {} };
		},
		// The feature's Enable switch: caption and tooltip from the board's feature record.
		FeatureSwitch: function (feature, order, width) {
			return { type: "toggle", name: feature.caption, desc: feature.desc, order: order, width: width || "full", get: feature.get, set: function (_, v) { feature.set(v); }, c: "feature" };
		},
		FeatureSwitches: function (order, features) {
			// The root page captions each switch with the feature's name alone; its own panel's switch keeps Enable.
			return kit.Pairs(order, null, features.map(function (f) {
				var named = Object.assign({}, f, { caption: String(f.caption).replace(/^Enable /, "") });
				return kit.FeatureSwitch(named);
			}));
		},
		StatusLine: function (getText, order, spaced) {
			var hidden = function () {
				return getText() == null;
			};
			var line = {
				type: "description",
				name: function () {
					var t = getText();
					return t ? color("HELP", t) : "";
				},
				fontSize: "medium",
				order: spaced ? 2 : order,
				hidden: hidden,
				c: "status",
			};
			if (!spaced) return line;
			return { type: "group", name: "", inline: true, order: order, hidden: hidden, args: { space: kit.Spacer(1), line: line } };
		},
		WarningLine: function (text, isWrong, order) {
			return {
				type: "description",
				name: function () {
					return color("OFF", typeof text === "function" ? text() : text);
				},
				fontSize: "medium",
				order: order,
				hidden: function () {
					return !isWrong();
				},
				c: "status",
			};
		},
		// Spacer, the silver Example label on its own line (no colon), then the message
		// line or lines indented under it.
		Example: function (order, hidden, getLines) {
			return {
				type: "group",
				name: "",
				inline: true,
				order: order,
				hidden: hidden,
				c: "example",
				args: {
					space: kit.Spacer(1),
					label: { type: "description", name: color("HELP", "Example"), fontSize: "medium", order: 2 },
					lines: kit.SubRow(3, null, [
						{
							type: "description",
							name: function () {
								var l = getLines();
								return Array.isArray(l) ? l.join("<br><br>") : l;
							},
							fontSize: "medium",
							width: GRID.ROW - GRID.SUB_INDENT,
						},
					]),
				},
			};
		},
		ResetRow: function (order, hidden, caption, desc, isDefault, reset, confirmText) {
			var r = row(order, hidden, [
				kit.Label(caption || " ", null, GRID.LABEL),
				{ type: "execute", name: "Reset", desc: desc, width: GRID.CONTROL, disabled: isDefault, confirm: !!confirmText, confirmText: confirmText, func: reset },
			], "reset");
			return r;
		},
		SubPanelTitle: function (parentName, name) {
			return parentName + " > " + name;
		},
	};

	window.GO = {
		ask: ask,
		GRID: GRID,
		page: page,
		settings: settings,
		kit: kit,
	};
})();
