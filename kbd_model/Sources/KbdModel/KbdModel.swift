import Cadova

@main
struct KbdModel {
  static func main() async {
    await Project(options: .format3D(.threeMF)) {
      for whiteKey in WhiteKey.allCases {
        await Model("key_\(whiteKey.rawValue)") {
          WhiteKeyGeom(key: whiteKey)
        }
      }

    }
  }
}
