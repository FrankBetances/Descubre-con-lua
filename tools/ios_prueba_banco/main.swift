// O-20261225-3: lee grabaciones de un banco con el mismo código que la app
// (ios/Runner/BancoDeVoces.swift) y las hace sonar con AVAudioPlayer.
// Uso: prueba <carpeta con banco.idx>
import AVFoundation
import Foundation

final class Fin: NSObject, AVAudioPlayerDelegate {
  var acabo = false
  func audioPlayerDidFinishPlaying(_ player: AVAudioPlayer, successfully flag: Bool) { acabo = flag }
}

let carpeta = URL(fileURLWithPath: CommandLine.arguments[1])
let nomes = try String(contentsOf: carpeta.appendingPathComponent("banco.idx"), encoding: .utf8)
  .split(separator: "\n").map { String($0.split(separator: "\t")[0]) }
var mal = 0
var corta: (nome: String, dur: Double) = ("", 1e9)
for n in nomes {
  guard let d = BancoDeVoces.datos(carpeta: carpeta, nome: n),
        let p = try? AVAudioPlayer(data: d, fileTypeHint: AVFileType.caf.rawValue),
        p.duration > 0.1, p.prepareToPlay()
  else { print("FALLO: \(n) no se abre"); mal += 1; continue }
  if p.duration < corta.dur { corta = (n, p.duration) }
}
if BancoDeVoces.datos(carpeta: carpeta, nome: "no_existe.m4a") != nil { print("FALLO: encuentra una voz que no existe"); mal += 1 }

// La más corta suena entera, a velocidad normal y a la de 0 a 2 años.
for velocidad in [Float(1), 0.8] where mal == 0 {
  let p = try AVAudioPlayer(data: BancoDeVoces.datos(carpeta: carpeta, nome: corta.nome)!, fileTypeHint: AVFileType.caf.rawValue)
  let fin = Fin()
  p.delegate = fin
  p.enableRate = true
  p.prepareToPlay()
  p.rate = velocidad
  let sono = p.play()
  let tope = Date().addingTimeInterval(corta.dur / Double(velocidad) + 10)
  while !fin.acabo && Date() < tope { RunLoop.main.run(until: Date().addingTimeInterval(0.05)) }
  if !sono || !fin.acabo { print("FALLO: \(corta.nome) a \(velocidad) no suena hasta el final"); mal += 1 }
}
print(mal == 0 ? "OK: \(nomes.count) voces del banco se abren y suenan (la más corta, \(corta.dur) s)" : "FALLO: \(mal)")
exit(mal == 0 ? 0 : 1)
