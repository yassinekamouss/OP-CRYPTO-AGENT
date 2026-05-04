import time
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text
from rich.table import Table

class AgentUI:
    """
    Interface utilisateur avancée basée sur 'rich'.
    Simule un Agent IA cryptographique.
    """
    def __init__(self):
        self.console = Console()
        # Palette de couleurs Cyberpunk / Agent
        self.theme_main = "#00FFAA"  # Vert/Cyan néon
        self.theme_accent = "#FF00AA" # Magenta néon
        self.theme_warn = "#FFCC00"  # Jaune
        
    def clear(self):
        """Nettoie le terminal pour une expérience propre."""
        self.console.clear()

    def show_welcome(self):
        """Affiche le panneau d'accueil stylisé."""
        title = Text(" ⚡ OP-CRYPTO-AGENT v1.0 ⚡ ", style=f"bold {self.theme_main} on #111111")
        subtitle = Text("Moteur Cryptographique Intelligent à Zéro Dépendance", style="italic dim white")
        
        panel = Panel(
            subtitle, 
            title=title, 
            border_style=self.theme_main,
            padding=(1, 4),
            expand=False
        )
        self.console.print(panel)
        self.console.print()

    def ask_algorithm(self) -> str:
        """Demande interactive de l'algorithme."""
        self.console.print(f"[bold {self.theme_main}]>[/] [bold white]Initialisation du module de sécurité...[/]")
        algo = Prompt.ask(
            f"[{self.theme_main}]?[/] Sélectionnez le protocole",
            choices=["rsa", "elgamal"],
            default="rsa"
        )
        self.console.print()
        return algo

    def ask_message(self) -> str:
        """Saisie du message utilisateur."""
        msg = Prompt.ask(f"[{self.theme_main}]?[/] [bold white]Saisissez la donnée classifiée à sécuriser[/]")
        self.console.print()
        return msg

    def thinking(self, task_description: str):
        """
        Retourne un contexte `rich.status` (le fameux spinner).
        Utilise le spinner "point" ou "bouncingBar" très représentatif des agents CLI.
        """
        # Le status s'utilise avec 'with ui.thinking(...):'
        return self.console.status(
            f"[bold {self.theme_warn}]Agent Process:[/] {task_description}", 
            spinner="bouncingBar", 
            spinner_style=self.theme_warn
        )

    def success(self, message: str):
        """Affiche une étape validée."""
        self.console.print(f"[bold green]✔[/] {message}")
        
    def step(self, message: str):
        """Affiche un sous-détail technique (ex: taille du module)."""
        self.console.print(f"  [dim cyan]⮑[/] {message}")

    def show_result(self, original: str, ciphertext, decrypted: str):
        """Affiche le rapport final dans un tableau propre et encadré."""
        table = Table(show_header=False, box=None, padding=(0, 2))
        table.add_column(style=f"bold {self.theme_main}", justify="right")
        table.add_column(style="white")
        
        table.add_row("Message Original :", original)
        
        # Formatage du cryptogramme pour éviter de polluer l'écran s'il est énorme
        c_str = str(ciphertext)
        if len(c_str) > 80:
            c_display = f"{c_str[:40]}[dim]...[/dim]{c_str[-30:]}"
        else:
            c_display = c_str
            
        table.add_row("Cryptogramme :", c_display)
        table.add_row("Texte Déchiffré :", f"[bold green]{decrypted}[/]")
        
        panel = Panel(
            table,
            title=f"[bold {self.theme_accent}]Rapport de Transmission[/]",
            border_style=self.theme_accent,
            padding=(1, 2),
            expand=False
        )
        self.console.print()
        self.console.print(panel)
        self.console.print(f"[dim italic]Fin de session cryptographique.[/]")
