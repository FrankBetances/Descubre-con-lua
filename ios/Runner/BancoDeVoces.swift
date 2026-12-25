import Foundation

/// Las grabaciones que van juntas en bancos (tools/voces_ios.py), como
/// `abrirGrabacion` de MainActivity.kt en Android: `banco.idx` dice en qué
/// banco está cada una, dónde empieza y cuánto ocupa.
enum BancoDeVoces {
  private static var indices: [String: Data] = [:]

  /// La grabación `nome` de `carpeta`, o nil si no está en ningún banco.
  static func datos(carpeta: URL, nome: String) -> Data? {
    guard let sitio = sitio(carpeta: carpeta, nome: nome),
          let banco = try? FileHandle(forReadingFrom: carpeta.appendingPathComponent("banco_\(sitio.banco).bin"))
    else { return nil }
    defer { try? banco.close() }
    guard (try? banco.seek(toOffset: sitio.pos)) != nil,
          let datos = try? banco.read(upToCount: sitio.tam),
          datos.count == sitio.tam
    else { return nil }
    return datos
  }

  private static func sitio(carpeta: URL, nome: String) -> (banco: String, pos: UInt64, tam: Int)? {
    let indice: Data
    if let xa = indices[carpeta.path] {
      indice = xa
    } else {
      guard let lido = try? Data(contentsOf: carpeta.appendingPathComponent("banco.idx")) else { return nil }
      indices[carpeta.path] = lido
      indice = lido
    }
    // Cada línea empieza por el nombre: se busca entero, con su tabulador.
    guard let r = indice.range(of: Data("\(nome)\t".utf8)),
          r.lowerBound == 0 || indice[r.lowerBound - 1] == 10 else { return nil }
    let fin = indice[r.upperBound...].firstIndex(of: 10) ?? indice.endIndex
    let partes = String(decoding: indice[r.upperBound..<fin], as: UTF8.self).split(separator: "\t")
    guard partes.count == 3, let pos = UInt64(partes[1]), let tam = Int(partes[2]) else { return nil }
    return (String(partes[0]), pos, tam)
  }
}
