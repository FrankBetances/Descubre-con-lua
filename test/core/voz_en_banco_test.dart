import 'dart:convert';

import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

/// Un paquete con las voces agrupadas: solo existe el índice del banco.
class _Agrupado extends CachingAssetBundle {
  @override
  Future<ByteData> load(String key) async {
    if (key != 'assets/voice/banco.idx') throw StateError('no está: $key');
    final b =
        utf8.encode('en_child_aaa_1.m4a\t0\t10\nen_child_bbb_2.m4a\t10\t9');
    return ByteData.sublistView(Uint8List.fromList(b));
  }
}

void main() {
  test('F-20261222-2: la voz agrupada en el banco cuenta como grabada',
      () async {
    final b = _Agrupado();
    expect(await vozSuelta(b, 'assets/voice/en_child_aaa_1.m4a'), isFalse);
    expect(await hayVoz(b, 'assets/voice/en_child_aaa_1.m4a'), isTrue);
    expect(await hayVoz(b, 'assets/voice/en_child_ccc_3.m4a'), isFalse);
  });
}
