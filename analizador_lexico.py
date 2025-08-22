# Integrantes del equipo:
# Cervantes Arrizon Victor 
# Navarro González Samantha
# Ruíz Mejorada Diego
# Vargas Valdez Bratt Anthony

import re
from collections import namedtuple

# Primera instrucción: imprimir nombres
print("=== ANALIZADOR LÉXICO PARA VISUAL BASIC ===")
print("Integrantes del equipo:")
print("1. Cervantes Arrizon Victor")
print("2. Navarro González Samantha")
print("3. Ruíz Mejorada Diego")
print("4. Vargas Valdez Bratt Anthony")
print()

# Definición de la estructura de token
Token = namedtuple('Token', ['tipo', 'valor', 'linea', 'columna'])

class AnalizadorLexicoVB:
    def __init__(self):
        # Expresiones regulares para tokens de Visual Basic
        self.patrones = [
            # Comentarios
            (r"'.*", "COMENTARIO"),
            
            # Palabras clave
            (r"\b(Module|Sub|Function|End|Dim|As|Integer|Double|String|Boolean|If|Then|Else|ElseIf|End If|For|To|Next|While|Do|Loop|Until|Select|Case|Class|Property|Return|Continue|Exit|Try|Catch|Finally|Throw|New|Me|MyBase|MyClass|Is|Not|And|Or|Xor|Mod|Const|ByVal|ByRef|Optional|ParamArray|Handles|Inherits|Implements|Interface|Namespace|Enum|Structure|With|WithEvents|ReadOnly|WriteOnly|Shared|Overloads|Overrides|Overridable|NotOverridable|MustOverride|Shadows|Static|SyncLock|End SyncLock|Declare|Lib|Alias|Get|Set|Let|RaiseEvent|AddHandler|RemoveHandler|Event|Delegate|Erase|Error|GoTo|GoSub|On Error|Resume|Option|Explicit|Compare|Private|Public|Friend|Protected|Global|ReDim|Preserve|Type|Then|Else|ElseIf)\b", "PALABRA_CLAVE"),
            
            # Tipos de datos
            (r"\b(Integer|Long|Single|Double|Decimal|String|Char|Boolean|Byte|Short|Date|Object)\b", "TIPO_DATO"),
            
            # Constantes booleanas
            (r"\b(True|False)\b", "BOOLEANO"),
            
            # Operadores
            (r"(\+|\-|\*|/|\\|\^|&|&&|\|\|)", "OPERADOR_ARITMETICO"),
            (r"(=|<>|<=|>=|<|>)", "OPERADOR_RELACIONAL"),
            (r"\b(And|Or|Not|Xor|Mod|Is)\b", "OPERADOR_LOGICO"),
            
            # Identificadores
            (r"[a-zA-Z_][a-zA-Z0-9_]*", "IDENTIFICADOR"),
            
            # Números
            (r"\b\d+\b", "ENTERO"),
            (r"\b\d+\.\d+([eE][-+]?\d+)?", "DECIMAL"),
            (r"&H[0-9a-fA-F]+", "HEXADECIMAL"),
            (r"&O[0-7]+", "OCTAL"),
            
            # Cadenas
            (r"\"[^\"]*\"", "CADENA"),
            
            # Símbolos
            (r"\(|\)|\[|\]|\{|\}", "PARENTESIS"),
            (r",|;|:|\.\.\.|\.", "PUNTUACION"),
            (r"::|\.|#", "OPERADOR_ACCESO"),
            
            # Espacios y saltos de línea (se ignoran)
            (r"\s+", None),
        ]
        
        # Compilar las expresiones regulares
        self.patrones_compilados = []
        for patron, tipo in self.patrones:
            self.patrones_compilados.append((re.compile(patron, re.IGNORECASE), tipo))
    
    def analizar(self, codigo):
        tokens = []
        linea_num = 1
        posicion = 0
        longitud = len(codigo)
        
        while posicion < longitud:
            # Saltar espacios en blanco
            if codigo[posicion] in ' \t':
                posicion += 1
                continue
                
            # Manejar saltos de línea
            if codigo[posicion] == '\n':
                linea_num += 1
                posicion += 1
                continue
                
            # Buscar coincidencia con los patrones
            coincide = False
            for patron, tipo in self.patrones_compilados:
                match = patron.match(codigo, posicion)
                if match:
                    valor = match.group()
                    if tipo:  # Ignorar tokens como espacios
                        tokens.append(Token(tipo, valor, linea_num, posicion))
                    posicion = match.end()
                    coincide = True
                    break
            
            if not coincide:
                # Carácter no reconocido
                tokens.append(Token("ERROR", codigo[posicion], linea_num, posicion))
                posicion += 1
        
        return tokens

def main():
    # Código de ejemplo en Visual Basic
    codigo_ejemplo = """
    Module Ejemplo
        Sub Main()
            ' Este es un comentario
            Dim numeroEntero As Integer = 42
            Dim numeroDecimal As Double = 3.14
            Dim texto As String = "Hola, mundo!"
            Dim flag As Boolean = True
            
            If numeroEntero > 10 And numeroDecimal < 5.0 Then
                Console.WriteLine(texto)
            Else
                Console.WriteLine("Condición no cumplida")
            End If
            
            ' Este es otro comentario
            For i As Integer = 1 To 10
                Console.WriteLine("Número: " & i)
            Next
        End Sub
    End Module
    """
    
    print("Código a analizar:")
    print(codigo_ejemplo)
    print()
    print("=== RESULTADO DEL ANÁLISIS LÉXICO ===")
    
    # Crear el analizador léxico
    analizador = AnalizadorLexicoVB()
    
    # Analizar el código
    tokens = analizador.analizar(codigo_ejemplo)
    
    # Mostrar los tokens encontrados
    print(f"{'TIPO':<20} {'VALOR':<30} {'LÍNEA':<6} {'COLUMNA':<8}")
    print("-" * 70)
    for token in tokens:
        print(f"{token.tipo:<20} {repr(token.valor):<30} {token.linea:<6} {token.columna:<8}")
    
    # Última instrucción: imprimir nombres
    print()
    print("=== FIN DE EJECUCIÓN ===")
    print("Integrantes del equipo:")
    print("1. Cervantes Arrizon Victor")
    print("2. Navarro González Samantha")
    print("3. Ruíz Mejorada Diego")
    print("4. Vargas Valdez Bratt Anthony")
    print()

if __name__ == "__main__":
    main()