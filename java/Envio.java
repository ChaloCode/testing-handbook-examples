public final class Envio {
    public static boolean envioGratis(String codigo, int centimos) {
        return centimos >= 10_000 || codigo.startsWith("VIP");
    }
}
