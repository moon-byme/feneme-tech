
(function () {
  var record = window.__fenemeFakeMaps = { maps: 0, polylines: [], markers: [] };
  function Overlay(list, options) { this.options = Object.assign({}, options); this.listeners = {}; list.push(this); }
  Overlay.prototype.setOptions = function (o) { Object.assign(this.options, o); };
  Overlay.prototype.setMap = function (m) { this.options.map = m; };
  Overlay.prototype.addListener = function (name, fn) { this.listeners[name] = fn; };
  function Polyline(o) { Overlay.call(this, record.polylines, o); }
  Polyline.prototype = Object.create(Overlay.prototype);
  function Marker(o) { Overlay.call(this, record.markers, o); }
  Marker.prototype = Object.create(Overlay.prototype);
  function Map(el) { record.maps += 1; el.setAttribute("data-fake-map", "true"); }
  Map.prototype.fitBounds = function () {};
  function LatLngBounds() {}
  LatLngBounds.prototype.extend = function () {};
  window.google = { maps: { Map: Map, Polyline: Polyline, Marker: Marker, LatLngBounds: LatLngBounds,
    SymbolPath: { CIRCLE: 0 }, importLibrary: function () { return Promise.resolve({}); } } };
  window.__fenemeMapsReady();
})();