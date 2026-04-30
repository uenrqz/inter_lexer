"""
derivation_tree.py - Generador de árboles de derivación
"""

from typing import List
from .ast_nodes import ASTNode


class DerivationTree:
    def __init__(self, root: ASTNode):
        self.root = root
    
    def print_tree(self, colors: dict = None) -> str:
        if colors is None:
            colors = {
                'RESET': '\033[0m',
                'CYAN': '\033[36m',
                'MAGENTA': '\033[35m',
                'GREEN': '\033[32m',
                'YELLOW': '\033[33m'
            }
        
        output = []
        output.append(f"{colors['CYAN']}┌─ Árbol de Derivación{colors['RESET']}\n")
        self._print_node(self.root, "", True, output, colors)
        return "".join(output)
    
    def _print_node(self, node: ASTNode, prefix: str, is_last: bool, 
                    output: List[str], colors: dict):
        connector = "└── " if is_last else "├── "
        node_str = self._colorize_node(node, colors)
        output.append(f"{prefix}{connector}{node_str}\n")
        
        if node.children:
            extension = "    " if is_last else "│   "
            for i, child in enumerate(node.children):
                is_last_child = (i == len(node.children) - 1)
                self._print_node(child, prefix + extension, is_last_child, output, colors)
    
    def _colorize_node(self, node: ASTNode, colors: dict) -> str:
        node_type = node.node_type
        reset = colors['RESET']
        
        if any(x in node_type for x in ['Condicional', 'Bucle', 'Función', 'Retorno']):
            color = colors['MAGENTA']
        elif 'Operación' in node_type or 'Asignación' in node_type:
            color = colors['YELLOW']
        elif any(x in node_type for x in ['Número', 'Cadena', 'Identificador']):
            color = colors['GREEN']
        else:
            color = colors['CYAN']
        
        if hasattr(node, 'value') and node.value and isinstance(node.value, (int, str)):
            return f"{color}{node_type}: {node.value}{reset}"
        if hasattr(node, 'name') and node.name:
            return f"{color}{node_type}[{node.name}]{reset}"
        if hasattr(node, 'operator') and node.operator:
            return f"{color}{node_type}[{node.operator}]{reset}"
        
        return f"{color}{node_type}{reset}"
    
    def get_statistics(self) -> dict:
        stats = {
            'total_nodes': 0,
            'leaf_nodes': 0,
            'max_depth': 0,
            'node_types': {},
        }
        
        def traverse(node, depth=0):
            stats['total_nodes'] += 1
            stats['max_depth'] = max(stats['max_depth'], depth)
            node_type = node.node_type
            stats['node_types'][node_type] = stats['node_types'].get(node_type, 0) + 1
            
            if len(node.children) == 0:
                stats['leaf_nodes'] += 1
            
            for child in node.children:
                traverse(child, depth + 1)
        
        traverse(self.root)
        return stats


class GrammarVisualizer:
    @staticmethod
    def print_bnf_rules(colors: dict = None):
        if colors is None:
            colors = {
                'RESET': '\033[0m',
                'CYAN': '\033[36m',
                'MAGENTA': '\033[35m',
                'GREEN': '\033[32m'
            }
        
        bnf_output = f"""
{colors['CYAN']}╔═══════════════════════════════════════════════════════════════╗
║         GRAMÁTICA BNF/EBNF DE ASTROLANG (Completa)         ║
╚═══════════════════════════════════════════════════════════════╝{colors['RESET']}

{colors['MAGENTA']}<programa>{colors['RESET']} ::= <bloque> | <programa> <bloque>

{colors['MAGENTA']}<bloque>{colors['RESET']} ::= <declaracion> | <sentencia> | <funcion>

{colors['MAGENTA']}<declaracion>{colors['RESET']} ::= NAVE <identificador> ":=" <expresion> ";"

{colors['MAGENTA']}<sentencia>{colors['RESET']} ::= <asignacion> | <condicional> | <bucle>

{colors['MAGENTA']}<condicional>{colors['RESET']} ::= PUERTA "(" <expresion> ")" {{...}}
                    | PUERTA ... CAMINO {{...}}

{colors['MAGENTA']}<bucle>{colors['RESET']} ::= ORBITA "(" <expresion> ")" {{...}}
             | RUTA "(" ... ")" {{...}}
             | INFINITO {{...}}

{colors['MAGENTA']}<expresion>{colors['RESET']} ::= <expr_logica>

{colors['MAGENTA']}<expr_logica>{colors['RESET']} ::= <expr_relacional>
                    | <expr_logica> "&&" <expr_relacional>

{colors['MAGENTA']}<expr_relacional>{colors['RESET']} ::= <expr_aritmetica>
                      | <expr_aritmetica> <op_relacional> <expr_aritmetica>

{colors['MAGENTA']}<expr_aritmetica>{colors['RESET']} ::= <termino>
                      | <expr_aritmetica> "+" <termino>

{colors['MAGENTA']}<termino>{colors['RESET']} ::= <factor>
           | <termino> "*" <factor>

{colors['MAGENTA']}<factor>{colors['RESET']} ::= <numero> | <identificador>
           | "(" <expresion> ")"

{colors['GREEN']}<numero>{colors['RESET']} ::= digito+  {{0-100}}
{colors['GREEN']}<identificador>{colors['RESET']} ::= letra (letra | digito)*
{colors['GREEN']}<cadena>{colors['RESET']} ::= '"' ... '"'

{colors['CYAN']}Palabras Reservadas:{colors['RESET']}
  NAVE, MISION, PUERTA, CAMINO, ORBITA, RUTA, INFINITO,
  TRANSMITIR, SEÑAL, VOLVER, AGUJERO, HORIZONTE, CUANTICO
"""
        return bnf_output
