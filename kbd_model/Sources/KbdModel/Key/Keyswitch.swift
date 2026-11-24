import Cadova

struct KeyswitchStemProfile: Geometry2D {
  static let crossSize = 4.1
  static let crossThickness = 1.2

  var body: any Geometry2D {
    BezierPath2D(from: [0, 0]) {
      line(x: 0, y: Self.crossSize / 2)
      line(
        x: Self.crossThickness / 2,
        y: Self.crossSize / 2)
      line(
        x: Self.crossThickness / 2,
        y: Self.crossThickness / 2)
      line(
        x: Self.crossSize / 2,
        y: Self.crossThickness / 2)
      line(x: Self.crossSize / 2, y: 0)
      line(x: 0, y: 0)
    }
    .filled()
    .symmetry(over: [.x, .y])
  }
}
struct KeyswitchStemMateGeom: Geometry3D {
  static let stemHeight = 3.6
  static let radius = 2.4

  var body: any Geometry3D {
    Circle(radius: Self.radius)
      .subtracting(KeyswitchStemProfile())
      .extruded(height: WhiteKeyGeom.height - Self.stemHeight)
      .aligned(at: .maxZ, .centerXY)
  }
}
