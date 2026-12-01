// START_ANLAGE.exe - startet das Menue START_ANLAGE.ps1 (liegt im selben Ordner) in diesem Fenster.
// Bauen (ohne Internet, Compiler ist in Windows enthalten):
//   C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe /nologo /target:exe /out:START_ANLAGE.exe werkzeuge\start_exe\StartAnlage.cs
using System;
using System.Diagnostics;
using System.IO;

class StartAnlage
{
    static int Main(string[] args)
    {
        Console.Title = "Sortieranlage - Start";
        string ordner = AppDomain.CurrentDomain.BaseDirectory;
        string skript = Path.Combine(ordner, "START_ANLAGE.ps1");
        if (!File.Exists(skript))
        {
            Console.ForegroundColor = ConsoleColor.Red;
            Console.WriteLine();
            Console.WriteLine("  START_ANLAGE.ps1 wurde nicht gefunden.");
            Console.WriteLine("  Die EXE muss im Projektordner neben START_ANLAGE.ps1 liegen");
            Console.WriteLine("  (ganzen Ordner von GitHub laden: Code -> Download ZIP -> entpacken).");
            Console.ResetColor();
            Console.WriteLine();
            Console.WriteLine("  Weiter mit ENTER");
            Console.ReadLine();
            return 1;
        }
        string extra = args.Length > 0 ? " -PiAdresse \"" + args[0] + "\"" : "";
        var info = new ProcessStartInfo
        {
            FileName = "powershell.exe",
            Arguments = "-NoProfile -ExecutionPolicy Bypass -File \"" + skript + "\"" + extra,
            WorkingDirectory = ordner,
            UseShellExecute = false
        };
        try
        {
            using (var p = Process.Start(info))
            {
                p.WaitForExit();
                return p.ExitCode;
            }
        }
        catch (Exception e)
        {
            Console.WriteLine("  PowerShell konnte nicht gestartet werden: " + e.Message);
            Console.WriteLine("  Weiter mit ENTER");
            Console.ReadLine();
            return 1;
        }
    }
}
