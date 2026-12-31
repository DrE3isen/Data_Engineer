(self.rspackChunk_JUPYTERLAB_CORE_OUTPUT=self.rspackChunk_JUPYTERLAB_CORE_OUTPUT||[]).push([[6725],{71439(){},80458(e,t,o){"use strict";o.r(t);var n=o(1324),a=o(38131),r=o(39197);async function i(e,t){await new Promise((t,o)=>{let n=document.createElement("script");n.onerror=o,n.onload=t,n.async=!0,document.head.appendChild(n),n.src=e}),await o.I("default");let n=window._JUPYTERLAB[t];await n.init(o.S.default)}async function l(e,t){try{let o=(await window._JUPYTERLAB[e].get(t))();return o.__scope__=e,o}catch(o){throw console.warn(`Failed to create module: package: ${e}; module: ${t}`),o}}function s(){return new Promise(e=>{"function"==typeof requestIdleCallback?requestIdleCallback(()=>e(),{timeout:5e3}):setTimeout(e,0)})}function p(e,t){return t.__scope__=e,t}async function u(){let e=[p("@jupyterlab/javascript-extension",o(5210)),p("@jupyterlab/json-extension",o(65102)),p("@jupyterlab/pdf-extension",o(49898)),p("@jupyterlab/vega5-extension",o(28334))],t=[p("@jupyter-notebook/application-extension",o(92840)),p("@jupyter-notebook/console-extension",o(89778)),p("@jupyter-notebook/docmanager-extension",o(47322)),p("@jupyter-notebook/documentsearch-extension",o(72954)),p("@jupyter-notebook/help-extension",o(71198)),p("@jupyter-notebook/notebook-extension",o(82642)),p("@jupyter-notebook/terminal-extension",o(60798)),p("@jupyterlab/application-extension",o(24778).default.filter(({id:e})=>["@jupyterlab/application-extension:context-menu","@jupyterlab/application-extension:faviconbusy","@jupyterlab/application-extension:router","@jupyterlab/application-extension:top-bar"].includes(e))),p("@jupyterlab/apputils-extension",o(11622).default.filter(({id:e})=>["@jupyterlab/apputils-extension:kernels-settings","@jupyterlab/apputils-extension:palette","@jupyterlab/apputils-extension:notification","@jupyterlab/apputils-extension:sanitizer","@jupyterlab/apputils-extension:sessionDialogs","@jupyterlab/apputils-extension:settings","@jupyterlab/apputils-extension:state","@jupyterlab/apputils-extension:subshell-settings","@jupyterlab/apputils-extension:themes","@jupyterlab/apputils-extension:themes-palette-menu","@jupyterlab/apputils-extension:toolbar-registry","@jupyterlab/apputils-extension:utilityCommands"].includes(e))),p("@jupyterlab/audio-extension",o(32666)),p("@jupyterlab/codemirror-extension",o(24942)),p("@jupyterlab/completer-extension",o(34716).default.filter(({id:e})=>["@jupyterlab/completer-extension:base-service","@jupyterlab/completer-extension:inline-completer","@jupyterlab/completer-extension:inline-completer-factory","@jupyterlab/completer-extension:inline-history","@jupyterlab/completer-extension:manager"].includes(e))),p("@jupyterlab/console-extension",o(61144).default.filter(({id:e})=>["@jupyterlab/console-extension:cell-executor","@jupyterlab/console-extension:completer","@jupyterlab/console-extension:factory","@jupyterlab/console-extension:foreign","@jupyterlab/console-extension:tracker"].includes(e))),p("@jupyterlab/csvviewer-extension",o(19614)),p("@jupyterlab/docmanager-extension",o(29402).default.filter(({id:e})=>["@jupyterlab/docmanager-extension:plugin","@jupyterlab/docmanager-extension:download","@jupyterlab/docmanager-extension:contexts","@jupyterlab/docmanager-extension:manager"].includes(e))),p("@jupyterlab/documentsearch-extension",o(61322).default.filter(({id:e})=>["@jupyterlab/documentsearch-extension:plugin"].includes(e))),p("@jupyterlab/filebrowser-extension",o(98202).default.filter(({id:e})=>["@jupyterlab/filebrowser-extension:factory","@jupyterlab/filebrowser-extension:default-file-browser"].includes(e))),p("@jupyterlab/fileeditor-extension",o(56626).default.filter(({id:e})=>["@jupyterlab/fileeditor-extension:plugin","@jupyterlab/fileeditor-extension:widget-factory"].includes(e))),p("@jupyterlab/help-extension",o(60538).default.filter(({id:e})=>["@jupyterlab/help-extension:resources"].includes(e))),p("@jupyterlab/htmlviewer-extension",o(42134)),p("@jupyterlab/hub-extension",o(57032)),p("@jupyterlab/imageviewer-extension",o(3240)),p("@jupyterlab/lsp-extension",o(76340)),p("@jupyterlab/mainmenu-extension",o(93990).default.filter(({id:e})=>["@jupyterlab/mainmenu-extension:plugin"].includes(e))),p("@jupyterlab/markedparser-extension",o(30074)),p("@jupyterlab/mathjax-extension",o(28920)),p("@jupyterlab/mermaid-extension",o(95368)),p("@jupyterlab/notebook-extension",o(15238).default.filter(({id:e})=>["@jupyterlab/notebook-extension:cell-executor","@jupyterlab/notebook-extension:code-console","@jupyterlab/notebook-extension:export","@jupyterlab/notebook-extension:factory","@jupyterlab/notebook-extension:page-handler","@jupyterlab/notebook-extension:tracker","@jupyterlab/notebook-extension:widget-factory"].includes(e))),p("@jupyterlab/pluginmanager-extension",o(20402)),p("@jupyterlab/services-extension",o(53814)),p("@jupyterlab/shortcuts-extension",o(78839)),p("@jupyterlab/terminal-extension",o(17482)),p("@jupyterlab/theme-light-extension",o(90446)),p("@jupyterlab/theme-dark-extension",o(20082)),p("@jupyterlab/theme-dark-high-contrast-extension",o(3210)),p("@jupyterlab/translation-extension",o(57380)),p("@jupyterlab/ui-components-extension",o(98268)),p("@jupyterlab/video-extension",o(27584))];switch(`/${n.PageConfig.getOption("notebookPage")}`){case"/tree":t=t.concat([p("@jupyterlab/application-extension",o(24778).default.filter(({id:e})=>["@jupyterlab/application-extension:commands"].includes(e))),p("@jupyterlab/cell-toolbar-extension",o(82598)),p("@jupyterlab/extensionmanager-extension",o(25718)),p("@jupyterlab/filebrowser-extension",o(98202).default.filter(({id:e})=>["@jupyterlab/filebrowser-extension:browser","@jupyterlab/filebrowser-extension:create-new-language-file","@jupyterlab/filebrowser-extension:download","@jupyterlab/filebrowser-extension:file-upload-status","@jupyterlab/filebrowser-extension:open-with","@jupyterlab/filebrowser-extension:settings","@jupyterlab/filebrowser-extension:share-file"].includes(e))),p("@jupyterlab/notebook-extension",o(15238).default.filter(({id:e})=>["@jupyterlab/notebook-extension:open-with-no-kernel"].includes(e))),p("@jupyter-notebook/tree-extension",o(490)),p("@jupyterlab/running-extension",o(59296).default.filter(({id:e})=>["@jupyterlab/running-extension:plugin"].includes(e))),p("@jupyterlab/settingeditor-extension",o(9168))]);break;case"/notebooks":t=t.concat([p("@jupyterlab/celltags-extension",o(93270)),p("@jupyterlab/cell-toolbar-extension",o(82598)),p("@jupyterlab/debugger-extension",o(96482).default.filter(({id:e})=>["@jupyterlab/debugger-extension:completions","@jupyterlab/debugger-extension:config","@jupyterlab/debugger-extension:debug-console","@jupyterlab/debugger-extension:main","@jupyterlab/debugger-extension:notebooks","@jupyterlab/debugger-extension:service","@jupyterlab/debugger-extension:sidebar","@jupyterlab/debugger-extension:sources","@jupyterlab/debugger-extension:display-registry"].includes(e))),p("@jupyterlab/logconsole-extension",o(9814)),p("@jupyterlab/metadataform-extension",o(73802)),p("@jupyterlab/notebook-extension",o(15238).default.filter(({id:e})=>["@jupyterlab/notebook-extension:active-cell-tool","@jupyterlab/notebook-extension:completer","@jupyterlab/notebook-extension:copy-output","@jupyterlab/notebook-extension:metadata-editor","@jupyterlab/notebook-extension:search","@jupyterlab/notebook-extension:toc","@jupyterlab/notebook-extension:tools","@jupyterlab/notebook-extension:update-raw-mimetype"].includes(e))),p("@jupyterlab/toc-extension",o(33608).default.filter(({id:e})=>["@jupyterlab/toc-extension:registry","@jupyterlab/toc-extension:tracker"].includes(e))),p("@jupyterlab/tooltip-extension",o(77060).default.filter(({id:e})=>["@jupyterlab/tooltip-extension:manager","@jupyterlab/tooltip-extension:notebooks"].includes(e)))]);break;case"/consoles":t=t.concat([p("@jupyterlab/tooltip-extension",o(77060).default.filter(({id:e})=>["@jupyterlab/tooltip-extension:manager","@jupyterlab/tooltip-extension:consoles"].includes(e)))]);break;case"/edit":t=t.concat([p("@jupyterlab/fileeditor-extension",o(56626).default.filter(({id:e})=>["@jupyterlab/fileeditor-extension:completer","@jupyterlab/fileeditor-extension:search"].includes(e))),p("@jupyterlab/markdownviewer-extension",o(67742))])}let u=[],b=[],d=e=>n.PageConfig.Extension.disabled.includes(e),c=(e,t)=>{console.warn(`Plugin ${e} does not start with the name of the extension providing it (${t}), which is disabled, so this plugin is disabled too. To keep it enabled, list the plugin ids to disable in disabledExtensions instead of ${t}.`)};function j(e){let t;return Array.isArray(t=Object.prototype.hasOwnProperty.call(e,"__esModule")?e.default:e)?t:[t]}function y(e,t,o){return{id:e.id,description:e.description,requires:e.requires??[],optional:e.optional??[],provides:e.provides??null,autoStart:e.autoStart,enabled:!o,extension:t.__scope__}}function*x(e){for(let t of j(e)){let o=n.PageConfig.Extension.isDisabled(t.id),a=o||d(e.__scope__);a&&!o&&c(t.id,e.__scope__),b.push(y(t,e,a)),a&&u.push(t.id),a||(yield t)}}let m=JSON.parse(n.PageConfig.getOption("federated_extensions")),g=[],h=[],f=[],k=[],w=[];async function v(){let e=await Promise.allSettled(w.map(e=>l(e.name,e.module))),t=[];return e.forEach(e=>{if("fulfilled"===e.status)try{t.push(...function(e){let t=[];for(let o of j(e))n.PageConfig.Extension.isDisabled(o.id)||c(o.id,e.__scope__),t.push(y(o,e,!0));return t}(e.value))}catch(e){console.error(e)}else console.error(e.reason)}),t}(await Promise.allSettled(m.map(async e=>(await i(`${n.URLExt.join(n.PageConfig.getOption("fullLabextensionsUrl"),e.name,e.load)}`,e.name),e)))).forEach(e=>{if("rejected"===e.status)return void console.error(e.reason);let t=e.value,o=d(t.name);t.extension&&(o?w.push({name:t.name,module:t.extension}):h.push(l(t.name,t.extension))),t.mimeExtension&&(o?w.push({name:t.name,module:t.mimeExtension}):f.push(l(t.name,t.mimeExtension))),t.style&&!o&&k.push(l(t.name,t.style))}),(await Promise.all(t)).forEach(e=>{for(let t of x(e))g.push(t)}),(await Promise.allSettled(h)).forEach(e=>{if("fulfilled"===e.status)for(let t of x(e.value))g.push(t);else console.error(e.reason)});let A=[];e.forEach(e=>{for(let t of x(e))A.push(t)}),(await Promise.allSettled(f)).forEach(e=>{if("fulfilled"===e.status)for(let t of x(e.value))A.push(t);else console.error(e.reason)}),(await Promise.allSettled(k)).filter(({status:e})=>"rejected"===e).forEach(({reason:e})=>{console.error(e)}),n.PageConfig.setOption("allPlugins",'{"/":{"@jupyter-notebook/application-extension":true,"@jupyter-notebook/console-extension":true,"@jupyter-notebook/docmanager-extension":true,"@jupyter-notebook/documentsearch-extension":true,"@jupyter-notebook/help-extension":true,"@jupyter-notebook/notebook-extension":true,"@jupyter-notebook/terminal-extension":true,"@jupyterlab/application-extension":["@jupyterlab/application-extension:context-menu","@jupyterlab/application-extension:faviconbusy","@jupyterlab/application-extension:router","@jupyterlab/application-extension:top-bar"],"@jupyterlab/apputils-extension":["@jupyterlab/apputils-extension:kernels-settings","@jupyterlab/apputils-extension:palette","@jupyterlab/apputils-extension:notification","@jupyterlab/apputils-extension:sanitizer","@jupyterlab/apputils-extension:sessionDialogs","@jupyterlab/apputils-extension:settings","@jupyterlab/apputils-extension:state","@jupyterlab/apputils-extension:subshell-settings","@jupyterlab/apputils-extension:themes","@jupyterlab/apputils-extension:themes-palette-menu","@jupyterlab/apputils-extension:toolbar-registry","@jupyterlab/apputils-extension:utilityCommands"],"@jupyterlab/audio-extension":true,"@jupyterlab/codemirror-extension":true,"@jupyterlab/completer-extension":["@jupyterlab/completer-extension:base-service","@jupyterlab/completer-extension:inline-completer","@jupyterlab/completer-extension:inline-completer-factory","@jupyterlab/completer-extension:inline-history","@jupyterlab/completer-extension:manager"],"@jupyterlab/console-extension":["@jupyterlab/console-extension:cell-executor","@jupyterlab/console-extension:completer","@jupyterlab/console-extension:factory","@jupyterlab/console-extension:foreign","@jupyterlab/console-extension:tracker"],"@jupyterlab/csvviewer-extension":true,"@jupyterlab/docmanager-extension":["@jupyterlab/docmanager-extension:plugin","@jupyterlab/docmanager-extension:download","@jupyterlab/docmanager-extension:contexts","@jupyterlab/docmanager-extension:manager"],"@jupyterlab/documentsearch-extension":["@jupyterlab/documentsearch-extension:plugin"],"@jupyterlab/filebrowser-extension":["@jupyterlab/filebrowser-extension:factory","@jupyterlab/filebrowser-extension:default-file-browser"],"@jupyterlab/fileeditor-extension":["@jupyterlab/fileeditor-extension:plugin","@jupyterlab/fileeditor-extension:widget-factory"],"@jupyterlab/help-extension":["@jupyterlab/help-extension:resources"],"@jupyterlab/htmlviewer-extension":true,"@jupyterlab/hub-extension":true,"@jupyterlab/imageviewer-extension":true,"@jupyterlab/lsp-extension":true,"@jupyterlab/mainmenu-extension":["@jupyterlab/mainmenu-extension:plugin"],"@jupyterlab/markedparser-extension":true,"@jupyterlab/mathjax-extension":true,"@jupyterlab/mermaid-extension":true,"@jupyterlab/notebook-extension":["@jupyterlab/notebook-extension:cell-executor","@jupyterlab/notebook-extension:code-console","@jupyterlab/notebook-extension:export","@jupyterlab/notebook-extension:factory","@jupyterlab/notebook-extension:page-handler","@jupyterlab/notebook-extension:tracker","@jupyterlab/notebook-extension:widget-factory"],"@jupyterlab/pluginmanager-extension":true,"@jupyterlab/services-extension":true,"@jupyterlab/shortcuts-extension":true,"@jupyterlab/terminal-extension":true,"@jupyterlab/theme-light-extension":true,"@jupyterlab/theme-dark-extension":true,"@jupyterlab/theme-dark-high-contrast-extension":true,"@jupyterlab/translation-extension":true,"@jupyterlab/ui-components-extension":true,"@jupyterlab/video-extension":true},"/tree":{"@jupyterlab/application-extension":["@jupyterlab/application-extension:commands"],"@jupyterlab/cell-toolbar-extension":true,"@jupyterlab/extensionmanager-extension":true,"@jupyterlab/filebrowser-extension":["@jupyterlab/filebrowser-extension:browser","@jupyterlab/filebrowser-extension:create-new-language-file","@jupyterlab/filebrowser-extension:download","@jupyterlab/filebrowser-extension:file-upload-status","@jupyterlab/filebrowser-extension:open-with","@jupyterlab/filebrowser-extension:settings","@jupyterlab/filebrowser-extension:share-file"],"@jupyterlab/notebook-extension":["@jupyterlab/notebook-extension:open-with-no-kernel"],"@jupyter-notebook/tree-extension":true,"@jupyterlab/running-extension":["@jupyterlab/running-extension:plugin"],"@jupyterlab/settingeditor-extension":true},"/notebooks":{"@jupyterlab/celltags-extension":true,"@jupyterlab/cell-toolbar-extension":true,"@jupyterlab/debugger-extension":["@jupyterlab/debugger-extension:completions","@jupyterlab/debugger-extension:config","@jupyterlab/debugger-extension:debug-console","@jupyterlab/debugger-extension:main","@jupyterlab/debugger-extension:notebooks","@jupyterlab/debugger-extension:service","@jupyterlab/debugger-extension:sidebar","@jupyterlab/debugger-extension:sources","@jupyterlab/debugger-extension:display-registry"],"@jupyterlab/logconsole-extension":true,"@jupyterlab/metadataform-extension":true,"@jupyterlab/notebook-extension":["@jupyterlab/notebook-extension:active-cell-tool","@jupyterlab/notebook-extension:completer","@jupyterlab/notebook-extension:copy-output","@jupyterlab/notebook-extension:metadata-editor","@jupyterlab/notebook-extension:search","@jupyterlab/notebook-extension:toc","@jupyterlab/notebook-extension:tools","@jupyterlab/notebook-extension:update-raw-mimetype"],"@jupyterlab/toc-extension":["@jupyterlab/toc-extension:registry","@jupyterlab/toc-extension:tracker"],"@jupyterlab/tooltip-extension":["@jupyterlab/tooltip-extension:manager","@jupyterlab/tooltip-extension:notebooks"]},"/consoles":{"@jupyterlab/tooltip-extension":["@jupyterlab/tooltip-extension:manager","@jupyterlab/tooltip-extension:consoles"]},"/edit":{"@jupyterlab/fileeditor-extension":["@jupyterlab/fileeditor-extension:completer","@jupyterlab/fileeditor-extension:search"],"@jupyterlab/markdownviewer-extension":true}}');let T=new a.PluginRegistry,P=o(95832).NotebookApp;T.registerPlugins(g);let B=o(6087).IServiceManager,S=await T.resolveRequiredService(B),C=new r.Signal({}),E=new P({pluginRegistry:T,serviceManager:S,mimeExtensions:A,disabled:{matches:u,patterns:n.PageConfig.Extension.disabled},availablePlugins:b,availablePluginsAdded:C});"true"===(n.PageConfig.getOption("exposeAppInBrowser")||"").toLowerCase()&&(window.jupyterapp=E),await E.start(),E.restored.then(s).then(v).then(e=>{C.emit(e)}).catch(e=>{console.error("Error when loading disabled federated extensions:",e)})}o(59753),o(71439),window.addEventListener("load",u)},59753(e,t,o){"use strict";o(48095),o(41680),o(50595),o(75200);var n=o(95292),a=o.n(n),r=o(49893),i=o.n(r),l=o(9383),s=o.n(l),p=o(56884),u=o.n(p),b=o(99088),d=o.n(b),c=o(27997),j=o.n(c),y=o(5296),x={};x.styleTagTransform=j(),x.setAttributes=u(),x.insert=s().bind(null,"head"),x.domAPI=i(),x.insertStyleElement=d(),a()(y.A,x),y.A&&y.A.locals&&y.A.locals,o(68591);var m=o(95296),g={};g.styleTagTransform=j(),g.setAttributes=u(),g.insert=s().bind(null,"head"),g.domAPI=i(),g.insertStyleElement=d(),a()(m.A,g),m.A&&m.A.locals&&m.A.locals;var h=o(98384),f={};f.styleTagTransform=j(),f.setAttributes=u(),f.insert=s().bind(null,"head"),f.domAPI=i(),f.insertStyleElement=d(),a()(h.A,f),h.A&&h.A.locals&&h.A.locals;var k=o(9755),w={};w.styleTagTransform=j(),w.setAttributes=u(),w.insert=s().bind(null,"head"),w.domAPI=i(),w.insertStyleElement=d(),a()(k.A,w),k.A&&k.A.locals&&k.A.locals;var v=o(99433),A={};A.styleTagTransform=j(),A.setAttributes=u(),A.insert=s().bind(null,"head"),A.domAPI=i(),A.insertStyleElement=d(),a()(v.A,A),v.A&&v.A.locals&&v.A.locals;var T=o(11781),P={};P.styleTagTransform=j(),P.setAttributes=u(),P.insert=s().bind(null,"head"),P.domAPI=i(),P.insertStyleElement=d(),a()(T.A,P),T.A&&T.A.locals&&T.A.locals;var B=o(75131),S={};S.styleTagTransform=j(),S.setAttributes=u(),S.insert=s().bind(null,"head"),S.domAPI=i(),S.insertStyleElement=d(),a()(B.A,S),B.A&&B.A.locals&&B.A.locals,o(70459);var C=o(7965),E={};E.styleTagTransform=j(),E.setAttributes=u(),E.insert=s().bind(null,"head"),E.domAPI=i(),E.insertStyleElement=d(),a()(C.A,E),C.A&&C.A.locals&&C.A.locals;var N=o(29404),_={};_.styleTagTransform=j(),_.setAttributes=u(),_.insert=s().bind(null,"head"),_.domAPI=i(),_.insertStyleElement=d(),a()(N.A,_),N.A&&N.A.locals&&N.A.locals;var D=o(58688),L={};L.styleTagTransform=j(),L.setAttributes=u(),L.insert=s().bind(null,"head"),L.domAPI=i(),L.insertStyleElement=d(),a()(D.A,L),D.A&&D.A.locals&&D.A.locals;var M=o(25455),z={};z.styleTagTransform=j(),z.setAttributes=u(),z.insert=s().bind(null,"head"),z.domAPI=i(),z.insertStyleElement=d(),a()(M.A,z),M.A&&M.A.locals&&M.A.locals,o(19894),o(89277),o(59344),o(47568),o(20550),o(14640),o(2645),o(66156),o(71462),o(44349),o(48175),o(5207),o(42442),o(50301),o(92045),o(93712),o(88551),o(51357),o(58119),o(71670),o(66029),o(85317),o(69471),o(17704),o(98419),o(39601),o(63562),o(38257),o(26021),o(53555),o(91749),o(69632),o(89821),o(83199),o(93992),o(59158),o(21462),o(43684),o(313),o(41315),o(28114),o(52400)},98384(e,t,o){"use strict";o.d(t,{A:()=>l});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r)()(a());i.push([e.id,`/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
|
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-NotebookSpacer {
  flex-grow: 1;
  flex-shrink: 1;
}

.jp-MainAreaWidget {
  height: 100%;
}

.jp-Toolbar > .jp-Toolbar-item {
  height: unset;
}

#jp-UserMenu {
  flex: 0 0 auto;
  display: flex;
  text-align: center;
}

.jp-MimeDocument .jp-RenderedJSON {
  background: var(--jp-layout-color0);
}

/* Hide the stub toolbar that appears above terminals and documents */

.jp-MainAreaWidget > .jp-Toolbar-micro {
  display: none;
}

#jp-NotebookLogo {
  /* bring logo to the front so it is selectable by tab*/
  z-index: 10;
}

/* Hide the notification status item */
.jp-Notification-Status {
  display: none;
}
`,""]);let l=i},5296(e,t,o){"use strict";o.d(t,{A:()=>p});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r),l=o(83146),s=i()(a());s.i(l.A),s.push([e.id,`/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

:root {
  --jp-private-topbar-height: 28px;
  /* Override the layout-2 color for the dark theme */
  --md-grey-800: #323232;
  --jp-notebook-max-width: 1200px;
}

/*
  Override the default background
  See https://github.com/jupyterlab/jupyterlab/pull/16519 for more information
*/
body.jp-ThemedContainer {
  margin: 0;
  padding: 0;
  background: var(--jp-layout-color2);
}

#main.jp-ThemedContainer {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: var(--jp-layout-color2);
}

#top-panel-wrapper {
  min-height: calc(1.5 * var(--jp-private-topbar-height));
  border-bottom: var(--jp-border-width) solid var(--jp-border-color0);
  background: var(--jp-layout-color1);
}

#top-panel {
  display: flex;
  min-height: calc(1.5 * var(--jp-private-topbar-height));
  padding-left: 5px;
  padding-right: 5px;
  margin-left: auto;
  margin-right: auto;
  max-width: 1200px;
}

#menu-panel-wrapper {
  min-height: var(--jp-private-topbar-height);
  background: var(--jp-layout-color1);
  border-bottom: var(--jp-border-width) solid var(--jp-border-color0);
  box-shadow: var(--jp-elevation-z1);
}

#menu-panel {
  display: flex;
  min-height: var(--jp-private-topbar-height);
  background: var(--jp-layout-color1);
  padding-left: 5px;
  padding-right: 5px;
  margin-left: auto;
  margin-right: auto;
  max-width: var(--jp-notebook-max-width);
}

#main-panel {
  margin-left: auto;
  margin-right: auto;
  max-width: var(--jp-notebook-max-width);
}

#spacer-widget-top {
  min-height: 16px;
}

/* Only edit pages should have a bottom space */

body[data-notebook='edit'] #spacer-widget-bottom {
  min-height: 16px;
}

/* Special case notebooks as document oriented pages */

[data-notebook]:not(body[data-notebook='notebooks']) #main-panel {
  box-shadow: var(--jp-elevation-z4);
}

.jp-TreePanel > .lm-TabPanel-stackedPanel {
  box-shadow: var(--jp-elevation-z4);
}

body[data-notebook='notebooks'] #main-panel {
  margin-left: unset;
  margin-right: unset;
  max-width: unset;
}

body[data-notebook='notebooks'] #spacer-widget-top {
  min-height: unset;
}

#main-panel > .jp-TreePanel {
  padding: 0px 5px;
}

@media only screen and (max-width: 760px) {
  #main-panel > .jp-TreePanel {
    margin: 0px -5px;
  }
}
`,""]);let p=s},83146(e,t,o){"use strict";o.d(t,{A:()=>l});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r)()(a());i.push([e.id,`/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|
| Adapted from JupyterLab's packages/application/style/sidepanel.css.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Variables
|----------------------------------------------------------------------------*/

:root {
  --jp-private-sidebar-tab-width: 32px;
}

/*-----------------------------------------------------------------------------
| SideBar
|----------------------------------------------------------------------------*/

/* Stack panels */

#jp-right-stack,
#jp-left-stack {
  display: flex;
  flex-direction: column;
  min-width: var(--jp-sidebar-min-width);
}

#jp-left-stack .jp-SidePanel-collapse,
#jp-right-stack .jp-SidePanel-collapse {
  display: flex;
  flex: 0 0 auto;
  min-height: 0;
  padding: 0;
}

#jp-left-stack .jp-SidePanel-collapse {
  justify-content: right;
}

#jp-right-stack .jp-SidePanel-collapse {
  justify-content: left;
}

#jp-left-stack .lm-StackedPanel,
#jp-right-stack .lm-StackedPanel {
  flex: 1 1 auto;
}
`,""]);let l=i},9755(e,t,o){"use strict";o.d(t,{A:()=>l});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r)()(a());i.push([e.id,"",""]);let l=i},99433(e,t,o){"use strict";o.d(t,{A:()=>l});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r)()(a());i.push([e.id,`.jp-Document {
  height: 100%;
}
`,""]);let l=i},11781(e,t,o){"use strict";o.d(t,{A:()=>l});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r)()(a());i.push([e.id,"",""]);let l=i},75131(e,t,o){"use strict";o.d(t,{A:()=>l});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r)()(a());i.push([e.id,`.jp-AboutNotebook .jp-Dialog-header {
  justify-content: center;
  padding: 0;
}

.jp-AboutNotebook-header {
  display: flex;
  flex-direction: row;
  align-items: center;
  padding: var(--jp-flat-button-padding);
}

.jp-AboutNotebook-header-text {
  margin-left: 16px;
}

.jp-AboutNotebook-version {
  color: var(--jp-ui-font-color1);
  font-size: var(--jp-ui-font-size1);
  padding-bottom: 30px;
  font-weight: 400;
  letter-spacing: 0.4px;
  line-height: 1.12;
  min-width: 360px;
  text-align: center;
}

.jp-AboutNotebook-body {
  display: flex;
  font-size: var(--jp-ui-font-size2);
  padding: var(--jp-flat-button-padding);
  color: var(--jp-ui-font-color1);
  text-align: center;
  flex-direction: column;
  min-width: 360px;
  overflow: hidden;
}

.jp-AboutNotebook-about-body pre {
  white-space: pre-wrap;
}

.jp-AboutNotebook-about-externalLinks {
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  color: var(--jp-warn-color0);
}

.jp-AboutNotebook-about-copyright {
  padding-top: 25px;
}

.jp-AboutJupyter .jp-Dialog-content {
  max-width: 480px;
}
`,""]);let l=i},7965(e,t,o){"use strict";o.d(t,{A:()=>p});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r),l=o(16623),s=i()(a());s.i(l.A),s.push([e.id,`/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
|
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/**
  Document oriented look for the notebook.
  This includes changes to the look and feel of the JupyterLab Notebook
  component like:
  - scrollbar to the right of the page
  - drop shadow on the notebook
  - smaller empty space at the bottom of the notebook
  - compact view on mobile
*/

/* Make the notebook take up the full width of the page when jp-mod-fullwidth is set */

body[data-notebook='notebooks']
  .jp-NotebookPanel.jp-mod-fullwidth
  .jp-WindowedPanel-outer {
  padding-left: unset;
  padding-right: unset !important;
  width: unset;
}

/* Keep the notebook centered on the page */

body[data-notebook='notebooks'] .jp-NotebookPanel-toolbar {
  padding-left: calc(calc(100% - var(--jp-notebook-max-width)) * 0.5);
  padding-right: calc(calc(100% - var(--jp-notebook-max-width)) * 0.5);
}

body[data-notebook='notebooks'] .jp-WindowedPanel-outer {
  width: unset !important;
  padding-top: unset;
  padding-left: calc(calc(100% - var(--jp-notebook-max-width)) * 0.5);
  padding-right: calc(
    calc(
        100% - var(--jp-notebook-max-width) - var(--jp-notebook-padding-offset)
      ) * 0.5
  ) !important;
  background: var(--jp-layout-color2);
}

body[data-notebook='notebooks'] .jp-WindowedPanel-inner {
  margin-top: var(--jp-notebook-toolbar-margin-bottom);
  /* Adjustments for the extra top and bottom notebook padding */
  margin-bottom: calc(4 * var(--jp-notebook-padding));
}

body[data-notebook='notebooks'] .jp-Notebook-cell {
  background: var(--jp-layout-color0);
}

/* Empty space at the bottom of the notebook (similar to classic) */
body[data-notebook='notebooks']
  .jp-Notebook.jp-mod-scrollPastEnd
  .jp-WindowedPanel-outer::after {
  min-height: 100px;
}

/* Fix background colors */

body[data-notebook='notebooks'] .jp-WindowedPanel-outer > * {
  background: var(--jp-layout-color0);
}

body[data-notebook='notebooks']
  .jp-Notebook.jp-mod-commandMode
  .jp-Cell.jp-mod-active.jp-mod-selected:not(.jp-mod-multiSelected) {
  background: var(--jp-layout-color0) !important;
}

body[data-notebook='notebooks']
  .jp-Notebook
  .jp-Notebook-cell:not(:first-child)::before {
  content: ' ';
  height: 100%;
  position: absolute;
  top: 0;
  width: 11px;
}

/* Cell toolbar adjustments */

body[data-notebook='notebooks'] .jp-cell-toolbar {
  background: unset;
  box-shadow: unset;
}

/** first code cell on mobile
    (keep the selector above the media query)
*/
body[data-notebook='notebooks']
  .jp-CodeCell[data-windowed-list-index='0']
  .jp-cell-toolbar {
  top: unset;
}

@media only screen and (max-width: 760px) {
  /* first code cell on mobile */
  body[data-notebook='notebooks']
    .jp-CodeCell[data-windowed-list-index='0']
    .jp-cell-toolbar {
    top: var(--jp-notebook-padding);
  }

  body[data-notebook='notebooks'] .jp-MarkdownCell .jp-cell-toolbar,
  body[data-notebook='notebooks'] .jp-RawCell .jp-cell-toolbar {
    top: calc(0.5 * var(--jp-notebook-padding));
  }
}

/* Tweak the notebook footer (to add a new cell) */
body[data-notebook='notebooks'] .jp-Notebook-footer {
  background: unset;
  width: 100%;
  margin-left: unset;
}

/* Mobile View */

body[data-format='mobile'] .jp-NotebookCheckpoint {
  display: none;
}

body[data-format='mobile'] .jp-WindowedPanel-outer > *:first-child {
  margin-top: 0;
}

body[data-format='mobile'] .jp-ToolbarButton .jp-DebuggerBugButton {
  display: none;
}

body[data-notebook='notebooks'] .jp-WindowedPanel-viewport {
  background: var(--jp-layout-color0);
  box-shadow: var(--jp-elevation-z4);

  /* Extra padding at the top and bottom so the notebook looks nicer */
  padding-top: calc(2 * var(--jp-notebook-padding));
  padding-bottom: calc(2 * var(--jp-notebook-padding));
}

/* Notebook box shadow */

body[data-notebook='notebooks']
  .jp-Notebook
  > *:first-child:last-child::before {
  content: '';
  position: absolute;
  top: 0;
  bottom: 0;
  left: 0;
  right: 0;
  box-shadow: 0px 0px 12px 1px var(--jp-shadow-umbra-color);
}

/* Additional customizations of the components on the notebook page */

.jp-NotebookKernelLogo {
  flex: 0 0 auto;
  display: flex;
  align-items: center;
  text-align: center;
  margin-right: 8px;
}

.jp-NotebookKernelLogo img {
  max-width: 28px;
  max-height: 28px;
  display: flex;
}

.jp-NotebookKernelStatus {
  margin: 0;
  font-weight: normal;
  font-size: var(--jp-ui-font-size1);
  color: var(--jp-ui-font-color0);
  font-family: var(--jp-ui-font-family);
  line-height: var(--jp-private-title-panel-height);
  padding-left: var(--jp-kernel-status-padding);
  padding-right: var(--jp-kernel-status-padding);
}

.jp-NotebookKernelStatus-error {
  background-color: var(--jp-error-color0);
}

.jp-NotebookKernelStatus-warn {
  background-color: var(--jp-warn-color0);
}

.jp-NotebookKernelStatus-info {
  background-color: var(--jp-info-color0);
}

.jp-NotebookKernelStatus-fade {
  animation: 0.5s fade-out forwards;
}

.jp-NotebookTrustedStatus {
  background: var(--jp-layout-color1);
  color: var(--jp-ui-font-color1);
  margin-top: 4px;
  margin-bottom: 4px;
  border: solid 1px var(--jp-border-color2);
  cursor: help;
}

.jp-NotebookTrustedStatus-not-trusted {
  cursor: pointer;
}

@keyframes fade-out {
  0% {
    opacity: 1;
  }
  100% {
    opacity: 0;
  }
}

#jp-title h1 {
  cursor: pointer;
  font-size: 18px;
  margin: 0;
  font-weight: normal;
  color: var(--jp-ui-font-color0);
  font-family: var(--jp-ui-font-family);
  line-height: calc(1.5 * var(--jp-private-title-panel-height));
  text-overflow: ellipsis;
  overflow: hidden;
  white-space: nowrap;
}

#jp-title h1:hover {
  background: var(--jp-layout-color2);
}

.jp-NotebookCheckpoint {
  font-size: 14px;
  margin-left: 5px;
  margin-right: 5px;
  font-weight: normal;
  color: var(--jp-ui-font-color0);
  font-family: var(--jp-ui-font-family);
  line-height: calc(1.5 * var(--jp-private-title-panel-height));
  text-overflow: ellipsis;
  overflow: hidden;
  white-space: nowrap;
}

.jp-skiplink {
  position: absolute;
  top: -100em;
}

.jp-skiplink:focus-within {
  position: absolute;
  z-index: 10000;
  top: 0;
  left: 46%;
  margin: 0 auto;
  padding: 1em;
  width: 15%;
  box-shadow: var(--jp-elevation-z4);
  border-radius: 4px;
  background: var(--jp-layout-color0);
  text-align: center;
}

.jp-skiplink:focus-within a {
  text-decoration: underline;
  color: var(--jp-content-link-color);
}
`,""]);let p=s},16623(e,t,o){"use strict";o.d(t,{A:()=>l});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r)()(a());i.push([e.id,`:root {
  --jp-notebook-toolbar-margin-bottom: 20px;
  --jp-notebook-padding-offset: 20px;

  --jp-kernel-status-padding: 5px;
}
`,""]);let l=i},29404(e,t,o){"use strict";o.d(t,{A:()=>l});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r)()(a());i.push([e.id,"",""]);let l=i},58688(e,t,o){"use strict";o.d(t,{A:()=>l});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r)()(a());i.push([e.id,`/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
|
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-FileBrowser-toolbar .jp-Toolbar-item.jp-DropdownMenu,
.jp-FileBrowser-toolbar .jp-Toolbar-item.jp-ToolbarButton,
.jp-FileBrowser-toolbar .jp-Toolbar-item.jp-CommandToolbarButton {
  border: solid 1px var(--jp-border-color2);
  margin: 1px;
  padding: 0px;
}

.jp-FileBrowser-toolbar > .jp-Toolbar-item.jp-ToolbarButton:hover,
.jp-FileBrowser-toolbar > .jp-Toolbar-item.jp-CommandToolbarButton:hover,
.jp-FileBrowser-toolbar > .jp-Toolbar-item.jp-DropdownMenu:hover {
  background: var(--neutral-fill-stealth-hover);
}

.jp-FileBrowser-toolbar .lm-MenuBar-item {
  height: var(--jp-private-toolbar-height);
  display: inline-flex;
  align-items: center;
}

.jp-FileBrowser-toolbar .jp-ToolbarButtonComponent {
  height: var(--jp-flat-button-height);
}

.jp-FileBrowser-toolbar jp-button.jp-ToolbarButtonComponent:hover {
  background: inherit;
}

.jp-DirListing-content .jp-DirListing-checkboxWrapper {
  visibility: visible;
}

/* Action buttons */

.jp-FileBrowser-toolbar > .jp-FileAction > .jp-ToolbarButtonComponent > svg {
  display: none;
}

.jp-FileBrowser-toolbar > #fileAction-delete {
  background-color: var(--jp-error-color1);
}

.jp-FileBrowser-toolbar
  .jp-ToolbarButtonComponent[data-command='filebrowser:delete']
  .jp-ToolbarButtonComponent-label {
  color: var(--jp-ui-inverse-font-color1);
}

.jp-FileBrowser-toolbar .jp-FileAction {
  border: solid 1px var(--jp-border-color2);
  margin: 1px;
  min-height: var(--jp-private-toolbar-height);
}

body[data-format='mobile'] #fileAction-placeholder {
  display: none;
}
`,""]);let l=i},95296(e,t,o){"use strict";o.d(t,{A:()=>l});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r)()(a());i.push([e.id,`.jp-FileBrowser {
  height: 100%;
}

.lm-TabPanel {
  height: 100%;
}

.jp-TreePanel .lm-TabPanel-tabBar {
  overflow: visible;
  min-height: 32px;
  border-bottom: unset;
  height: var(--jp-private-toolbar-height);
}

.jp-TreePanel .lm-TabBar-content {
  height: 100%;
}

.jp-TreePanel .lm-TabBar-tab {
  flex: 0 1 auto;
  color: var(--jp-ui-font-color0);
  font-size: var(--jp-ui-font-size1);
  height: 100%;
}

.jp-TreePanel .lm-TabBar-tabLabel {
  padding-left: 5px;
  padding-right: 5px;
}

.jp-FileBrowser-toolbar.jp-Toolbar .jp-ToolbarButtonComponent {
  width: unset;
}

.jp-FileBrowser-toolbar > .jp-Toolbar-item {
  flex-direction: column;
  justify-content: center;
}

.jp-DropdownMenu .lm-MenuBar-itemIcon svg {
  vertical-align: sub;
}

jp-button[data-command='filebrowser:refresh'] .jp-ToolbarButtonComponent-label {
  display: none;
}

.jp-TreePanel .lm-TabBar-tabIcon svg {
  vertical-align: sub;
}
`,""]);let l=i},25455(e,t,o){"use strict";o.d(t,{A:()=>l});var n=o(8645),a=o.n(n),r=o(60278),i=o.n(r)()(a());i.push([e.id,"",""]);let l=i},91125(e){"use strict";e.exports="data:image/svg+xml;utf8,<svg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 11 11%27><path d=%27M2.5 8.5 L5.5 2.5 L8.5 8.5 Z%27 fill=%27black%27/></svg>"}}]);