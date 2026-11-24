import Cadova

enum WhiteKey: String, Sendable, CaseIterable {
  case c, d, e, f, g, a, b

  func adjacentBlackKeys() -> (BlackKey?, BlackKey?) {
    switch self {
    case .c: return (nil, .cSharp)
    case .d: return (.cSharp, .dSharp)
    case .e: return (.dSharp, nil)
    case .f: return (nil, .fSharp)
    case .g: return (.fSharp, .gSharp)
    case .a: return (.gSharp, .aSharp)
    case .b: return (.aSharp, nil)
    }
  }
}

struct WhiteKeyGeom: Geometry3D {
  let key: WhiteKey

  static let height = 10.0
  static let width = 23.0
  static let length = 150.0
  static let keyswitchMateDistanceFromFrontWall = 7.0

  var body: any Geometry3D {
    let (leftBlackKey, rightBlackKey) = key.adjacentBlackKeys()

    let blackKeyHoles = Empty<D2>()
      .adding {
        if let leftBlackKey {
          Rectangle(
            x: BlackKeyGeom.width / 2 + Key.gap
              + BlackKeyGeom.offsets[
                leftBlackKey]!,
            y: BlackKeyGeom.length
          )
          .aligned(at: .minX, .maxY)
        }
        if let rightBlackKey {
          Rectangle(
            x: BlackKeyGeom.width / 2 + Key.gap
              - BlackKeyGeom.offsets[
                rightBlackKey]!,
            y: BlackKeyGeom.length
          )
          .aligned(at: .maxX, .maxY)
          .translated(x: Self.width)
        }
      }

    Rectangle(x: Self.width, y: Self.length)
      .aligned(at: .maxY, .minX)
      .subtracting {
        // black key holes
        blackKeyHoles
      }
      .extruded(height: Key.wallThickness)
      .adding {
        // front wall
        Box(
          x: Self.width, y: Key.wallThickness,
          z: Self.height
        )
        .aligned(at: .minY, .minX, .maxZ)
        .translated(y: -Self.length)
      }
      .adding {
        KeyswitchStemMateGeom()
          .translated(
            x: Self.width / 2,
            y: -Self.length + Self.keyswitchMateDistanceFromFrontWall
              + Key.wallThickness)
      }
      .readingEdges(matching: .on(.xz).along(.x)) {
        geom, edges in
        let backEdge = edges[0]
        let backHook = BezierPath2D(from: [0, Key.backHookLength]) {
          let halfLen = backEdge.length / 2
          line(x: halfLen, y: Key.backHookLength)
          line(x: halfLen, y: Key.backHookLength - Key.backHookThickness)
          line(x: halfLen - Key.backHookBiteDepth, y: Key.backHookLength - Key.backHookThickness)
          line(x: halfLen - Key.backHookBiteDepth, y: 0)
          line(x: 0, y: 0)
        }
        .filled()
        .symmetry(over: .x)
        .aligned(at: .minX, .minY)
        .extruded(height: Key.wallThickness)
        .translated(x: backEdge.vertices[0].x)
        Union {
          geom
          backHook
        }
      }
  }
}
