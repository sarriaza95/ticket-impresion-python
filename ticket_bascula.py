import tkinter as tk
from tkinter import ttk, messagebox
import win32print


TICKET_WIDTH = 40  # columnas (la TM-U220 a 16cpi da unas ~40 cols)


def center(text, width=TICKET_WIDTH):
    text = text[:width]
    return text.center(width)


def left(text, width=TICKET_WIDTH):
    text = text[:width]
    return text.ljust(width)


class TicketApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ticket báscula")

        main = ttk.Frame(root, padding=10)
        main.grid(row=0, column=0, sticky="nsew")

        # --- Variables de formulario ---
        self.ticket = tk.StringVar(value="1")

        # Línea de Valor (Tara / Bruto)
        self.valor_tara = tk.StringVar()
        self.valor_bruto = tk.StringVar()

        self.fecha_entrada = tk.StringVar()
        self.hora_entrada = tk.StringVar()
        self.fecha_salida = tk.StringVar()
        self.hora_salida = tk.StringVar()
        self.cliente = tk.StringVar()
        self.producto = tk.StringVar()
        self.conductor = tk.StringVar()
        self.cedula = tk.StringVar()
        self.placa = tk.StringVar()

        # Peso KG
        self.peso_bruto = tk.StringVar()
        self.peso_tara = tk.StringVar()
        self.peso_neto = tk.StringVar()

        self.nota = tk.StringVar()

        # --- Impresoras ---
        self.printer_var = tk.StringVar()
        printers = win32print.EnumPrinters(
            win32print.PRINTER_ENUM_LOCAL | win32print.PRINTER_ENUM_CONNECTIONS
        )
        self.printers = [p[2] for p in printers]

        # --- Layout ---
        row = 0

        ttk.Label(main, text="Impresora:").grid(row=row, column=0, sticky="e", pady=2)
        self.printer_combo = ttk.Combobox(
            main, textvariable=self.printer_var, values=self.printers, width=40
        )
        self.printer_combo.grid(row=row, column=1, sticky="w", pady=2)
        if self.printers:
            self.printer_var.set(self.printers[0])
        row += 1

        self._add_entry(main, "Ticket Nº:", self.ticket, row); row += 1

        ttk.Separator(main).grid(row=row, column=0, columnspan=2, sticky="ew", pady=5)
        row += 1

        self._add_entry(main, "Valor Tara (C$):", self.valor_tara, row); row += 1
        self._add_entry(main, "Valor Bruto (C$):", self.valor_bruto, row); row += 1

        ttk.Separator(main).grid(row=row, column=0, columnspan=2, sticky="ew", pady=5)
        row += 1

        self._add_entry(main, "Fecha entrada:", self.fecha_entrada, row); row += 1
        self._add_entry(main, "Hora entrada:", self.hora_entrada, row); row += 1
        self._add_entry(main, "Fecha salida:", self.fecha_salida, row); row += 1
        self._add_entry(main, "Hora salida:", self.hora_salida, row); row += 1
        self._add_entry(main, "Cliente:", self.cliente, row); row += 1
        self._add_entry(main, "Producto:", self.producto, row); row += 1
        self._add_entry(main, "Conductor:", self.conductor, row); row += 1
        self._add_entry(main, "Cédula:", self.cedula, row); row += 1
        self._add_entry(main, "Placa:", self.placa, row); row += 1

        ttk.Separator(main).grid(row=row, column=0, columnspan=2, sticky="ew", pady=5)
        row += 1

        self._add_entry(main, "Peso Bruto (kg):", self.peso_bruto, row); row += 1
        self._add_entry(main, "Peso Tara (kg):", self.peso_tara, row); row += 1
        self._add_entry(main, "Peso Neto (kg):", self.peso_neto, row); row += 1

        ttk.Separator(main).grid(row=row, column=0, columnspan=2, sticky="ew", pady=5)
        row += 1

        self._add_entry(main, "Nota (opcional):", self.nota, row, width=40); row += 1

        ttk.Separator(main).grid(row=row, column=0, columnspan=2, sticky="ew", pady=5)
        row += 1

        # Botones
        btn_frame = ttk.Frame(main)
        btn_frame.grid(row=row, column=0, columnspan=2, pady=5)

        ttk.Button(btn_frame, text="Imprimir", command=self.on_print).grid(
            row=0, column=0, padx=5
        )
        ttk.Button(btn_frame, text="Cerrar", command=root.destroy).grid(
            row=0, column=1, padx=5
        )

    def _add_entry(self, parent, label, var, row, width=30):
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="e", pady=2)
        ttk.Entry(parent, textvariable=var, width=width).grid(
            row=row, column=1, sticky="w", pady=2
        )

    # ------------------------------------------------------------------ #
    #  Construcción del texto del ticket
    # ------------------------------------------------------------------ #
    def build_ticket_text(self):
        lines = []

        # Encabezado: ajusta estos textos a tu empresa
        lines.append(center("SERVICIO DE BASCULA"))
        lines.append(center("GRANOS NICARAGUA SA"))
        lines.append(center("RUC: 031 0000 460094"))
        lines.append(left(f"Ticket: {self.ticket.get()}"))
        lines.append("")

        # Valor
        vt = self.valor_tara.get() or "0"
        vb = self.valor_bruto.get() or "0"
        lines.append(
            left(f"Valor Tara: C${vt} / Bruto: C${vb}")
        )

        # Datos de entrada/salida
        lines.append(left(f"Fecha entrada: {self.fecha_entrada.get()}"))
        lines.append(left(f"Hora  entrada: {self.hora_entrada.get()}"))
        lines.append(left(f"Fecha salida : {self.fecha_salida.get()}"))
        lines.append(left(f"Hora  salida : {self.hora_salida.get()}"))
        lines.append(left(f"Cliente: {self.cliente.get()}"))
        lines.append(left(f"Producto: {self.producto.get()}"))
        lines.append(left(f"Conductor: {self.conductor.get()}"))
        lines.append(left(f"Cédula: {self.cedula.get()}"))
        lines.append(left(f"Placa : {self.placa.get()}"))

        lines.append("")
        lines.append(center("PESO KG"))
        lines.append("")
        lines.append(left(f"Bruto: {self.peso_bruto.get()}"))
        lines.append(left(f"Tara : {self.peso_tara.get()}"))
        lines.append(left(f"Neto : {self.peso_neto.get()}"))

        lines.append("")
        # Líneas de firma
        linea_firma = "-" * 18
        espacio = " " * 4
        lines.append(linea_firma + espacio + linea_firma)
        lines.append(
            left("ENTREGUE", 18) + espacio + left("RECIBI", 18)
        )
        lines.append(
            left("CONFORME", 18) + espacio + left("CONFORME", 18)
        )

        # Nota opcional
        if self.nota.get().strip():
            lines.append("")
            lines.append(left(self.nota.get()))

        # Agregar un par de saltos extra al final
        lines.append("")
        lines.append("")

        ticket_text = "\r\n".join(lines)
        return ticket_text

    # ------------------------------------------------------------------ #
    #  Impresión
    # ------------------------------------------------------------------ #
    def print_raw(self, printer_name, text):
        # Enviar texto en modo RAW (matricial)
        hPrinter = win32print.OpenPrinter(printer_name)
        try:
            job = ("Ticket bascula", None, "RAW")
            hJob = win32print.StartDocPrinter(hPrinter, 1, job)
            win32print.StartPagePrinter(hPrinter)
            win32print.WritePrinter(hPrinter, text.encode("cp437", errors="replace"))
            win32print.EndPagePrinter(hPrinter)
            win32print.EndDocPrinter(hPrinter)
        finally:
            win32print.ClosePrinter(hPrinter)

    def on_print(self):
        if not self.printers:
            messagebox.showerror("Error", "No hay impresoras instaladas en el sistema.")
            return

        printer_name = self.printer_var.get().strip()
        if not printer_name:
            printer_name = win32print.GetDefaultPrinter()

        ticket_text = self.build_ticket_text()

        try:
            self.print_raw(printer_name, ticket_text)
        except Exception as e:
            messagebox.showerror("Error de impresión", str(e))
            return

        # Preguntar si quiere otro ticket
        again = messagebox.askyesno(
            "Impresión finalizada",
            "El ticket se imprimió correctamente.\n\n¿Desea generar otro?"
        )
        if again:
            self.clear_form()
        else:
            self.root.destroy()

    def clear_form(self):
        # Limpia los campos, incrementa el ticket
        try:
            n = int(self.ticket.get())
            self.ticket.set(str(n + 1))
        except ValueError:
            pass

        for var in [
            self.valor_tara,
            self.valor_bruto,
            self.fecha_entrada,
            self.hora_entrada,
            self.fecha_salida,
            self.hora_salida,
            self.cliente,
            self.producto,
            self.conductor,
            self.cedula,
            self.placa,
            self.peso_bruto,
            self.peso_tara,
            self.peso_neto,
            self.nota,
        ]:
            var.set("")


if __name__ == "__main__":
    root = tk.Tk()
    app = TicketApp(root)
    root.mainloop()
