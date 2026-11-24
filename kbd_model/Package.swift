// swift-tools-version: 6.3
// The swift-tools-version declares the minimum version of Swift required to build this package.

import PackageDescription

let package = Package(
  name: "KbdModel",
  dependencies: [
    .package(url: "https://github.com/tomasf/Cadova.git", from: "1.0.0")
  ],
  targets: [
    .executableTarget(
      name: "KbdModel",
      dependencies: ["Cadova"],
      swiftSettings: [.interoperabilityMode(.Cxx)]
    )
  ],
  swiftLanguageModes: [.v6],

)
