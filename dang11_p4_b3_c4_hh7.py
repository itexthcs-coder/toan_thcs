import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang11_p4_b3_c4_hh7(self):
    # Dạng 11: Khai thác cặp góc phụ nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_BD = random.randint(3, 7)
        len_CE = random.randint(4, 9)
        len_DE = len_BD + len_CE

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,0);\n"
            "\\coordinate (D) at (-1.8,0);\n"
            "\\coordinate (E) at (2.4,0);\n"
            "\\coordinate (x) at (-2.8,0);\n"
            "\\coordinate (y) at (3.4,0);\n"
            "\\coordinate (B) at (-1.8,2.4);\n"
            "\\coordinate (C) at (2.4,1.8);\n"
            "\\draw[line width=1pt] (x)--(y) (A)--(B)--(C)--cycle (B)--(D) (C)--(E);\n"
            "\\fill (A) circle (1pt) node[below] {$A$};\n"
            "\\fill (D) circle (1pt) node[below] {$D$};\n"
            "\\fill (E) circle (1pt) node[below] {$E$};\n"
            "\\fill (B) circle (1pt) node[above left] {$B$};\n"
            "\\fill (C) circle (1pt) node[above right] {$C$};\n"
            "\\node[below] at (x) {$x$};\n"
            "\\node[below] at (y) {$y$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ vuông tại $A$ có $AB = AC$. Qua $A$ vẽ đường thẳng $xy$ sao cho $B$ và $C$ nằm cùng phía đối với $xy$. Kẻ $BD \\perp xy$ ($D \\in xy$) và $CE \\perp xy$ ($E \\in xy$). Biết $BD = %s\\text{ cm}$ và $CE = %s\\text{ cm}$. \\\\*
            a) Chứng minh rằng $\\widehat{DBA} = \\widehat{EAC}$. \\\\*
            b) Chứng minh $\\Delta DBA = \\Delta EAC$, từ đó tính độ dài đoạn thẳng $DE$.
            %s'''
            % (len_BD, len_CE, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $BD \\perp xy$ nên $\\widehat{BDA} = 90^\\circ$. Xét $\\Delta ABD$ có $\\widehat{DBA} + \\widehat{DAB} = 90^\\circ$ (1).\\\\*
            Mặt khác, trên đường thẳng $xy$, điểm $A$ nằm giữa $D$ và $E$, lại có $\\widehat{BAC} = 90^\\circ$ nên:\\\\*
            $\\widehat{DAB} + \\widehat{BAC} + \\widehat{EAC} = 180^\\circ \\Rightarrow \\widehat{DAB} + 90^\\circ + \\widehat{EAC} = 180^\\circ \\Rightarrow \\widehat{DAB} + \\widehat{EAC} = 90^\\circ$ (2).\\\\*
            Từ (1) và (2) suy ra $\\widehat{DBA} = \\widehat{EAC}$ (cùng phụ với $\\widehat{DAB}$).
            \\item Xét $\\Delta DBA$ và $\\Delta EAC$ có:\\\\*
            $\\widehat{DBA} = \\widehat{EAC}$ (chứng minh ở câu a);\\\\*
            $AB = AC$ (theo giả thiết);\\\\*
            $\\widehat{DAB} = \\widehat{ECA}$ (vì $\\widehat{DAB} = 90^\\circ - \\widehat{EAC} = \\widehat{ECA}$ trong $\\Delta ACE$ vuông tại $E$).\\\\*
            Vậy $\\Delta DBA = \\Delta EAC$ (g.c.g).\\\\*
            Suy ra $AE = BD = %s\\text{ cm}$ và $AD = CE = %s\\text{ cm}$ (các cạnh tương ứng).\\\\*
            Vì $A$ nằm giữa $D$ và $E$ nên $DE = AD + AE = %s + %s = %s\\text{ cm}$.
            \\end{enumEX}'''
            % (len_BD, len_CE, len_CE, len_BD, len_DE)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
