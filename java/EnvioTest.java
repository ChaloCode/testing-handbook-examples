public final class EnvioTest {
    public static void main(String[] args) {
        verificar("VIP-1", 10_000, true);
    }

    private static void verificar(String codigo, int centimos, boolean esperado) {
        boolean resultado = Envio.envioGratis(codigo, centimos);
        if (resultado != esperado) {
            throw new AssertionError(codigo + " (" + centimos + "): esperado "
                    + esperado + ", obtenido " + resultado);
        }
        System.out.println("OK: " + codigo + " (" + centimos + ")");
    }
}
