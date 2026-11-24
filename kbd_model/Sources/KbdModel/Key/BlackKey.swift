import Cadova

enum BlackKey: String, Sendable, CaseIterable {
  case cSharp, dSharp, fSharp, gSharp, aSharp

}

struct BlackKeyGeom: Geometry3D {
  static let height = 20.0
  static let width = 14.0
  static let length = 100.0
  static let offsets: [BlackKey: Double] = [
    .cSharp: -2, .dSharp: 2, .fSharp: -3, .gSharp: 0, .aSharp: 3,
  ]

  var body: any Geometry3D {
    Box(x: Self.width, y: Self.length, z: Self.height)
  }
}
