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

def bt_dang15_p4_b3_c4_hh7(self):
    # Dạng 15: Kết hợp hệ quả góc - góc - cạnh từ Thử thách nhỏ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ang_A = random.choice([50, 60, 70, 80])
        ang_B = random.choice([45, 50, 55, 65])
        ang_C = 180 - ang_A - ang_B
        len_BC = random.randint(6, 12)
        len_BM = random.randint(3, 7)
        len_MC = random.randint(7, 14)

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (-2.5,2.2);\n"
            "\\coordinate (B) at (-3.5,0);\n"
            "\\coordinate (C) at (-1.0,0);\n"
            "\\coordinate (M) at (-4.2,-1.5);\n"
            "\\coordinate (D) at (2.5,2.2);\n"
            "\\coordinate (E) at (1.5,0);\n"
            "\\coordinate (F) at (4.0,0);\n"
            "\\coordinate (N) at (0.8,-1.5);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(M)--(C) (D)--(E)--(F)--cycle (E)--(N)--(F);\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[left] {$B$};\n"
            "\\fill (C) circle (1pt) node[right] {$C$};\n"
            "\\fill (M) circle (1pt) node[below] {$M$};\n"
            "\\fill (D) circle (1pt) node[above] {$D$};\n"
            "\\fill (E) circle (1pt) node[left] {$E$};\n"
            "\\fill (F) circle (1pt) node[right] {$F$};\n"
            "\\fill (N) circle (1pt) node[below] {$N$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ và $\\Delta DEF$ có $BC = EF = %s\\text{ cm}$, $\\widehat{B} = \\widehat{E} = %s^\\circ$ và $\\widehat{A} = \\widehat{D} = %s^\\circ$. Trên tia đối của tia $BA$ lấy điểm $M$, trên tia đối của tia $ED$ lấy điểm $N$ sao cho $BM = EN = %s\\text{ cm}$. \\\\*
            a) Tính số đo $\\widehat{ACB}$ và chứng minh rằng $\\Delta ABC = \\Delta DEF$. \\\\*
            b) Chứng minh rằng $\\Delta MBC = \\Delta NEF$, từ đó tính độ dài đoạn thẳng $NF$ biết $MC = %s\\text{ cm}$.
            %s'''
            % (len_BC, ang_B, ang_A, len_BM, len_MC, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta ABC$, theo định lí tổng ba góc của một tam giác ta có:\\\\*
            $\\widehat{ACB} = 180^\\circ - (\\widehat{A} + \\widehat{B}) = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.\\\\*
            Tương tự trong $\\Delta DEF$: $\\widehat{DFE} = 180^\\circ - (\\widehat{D} + \\widehat{E}) = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.\\\\*
            Suy ra $\\widehat{ACB} = \\widehat{DFE} = %s^\\circ$.\\\\*
            Xét $\\Delta ABC$ và $\\Delta DEF$ có:\\\\*
            $\\widehat{B} = \\widehat{E} = %s^\\circ$ (theo giả thiết);\\\\*
            $BC = EF = %s\\text{ cm}$ (theo giả thiết);\\\\*
            $\\widehat{ACB} = \\widehat{DFE} = %s^\\circ$ (chứng minh trên).\\\\*
            Vậy $\\Delta ABC = \\Delta DEF$ (g.c.g).
            \\item Vì $BM$ và $BA$ là hai tia đối nhau nên $\\widehat{MBC} = 180^\\circ - \\widehat{ABC} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*
            Tương tự, $\\widehat{NEF} = 180^\\circ - \\widehat{DEF} = 180^\\circ - %s^\\circ = %s^\\circ$. Do đó $\\widehat{MBC} = \\widehat{NEF}$.\\\\*
            Xét $\\Delta MBC$ và $\\Delta NEF$ có:\\\\*
            $BM = EN = %s\\text{ cm}$ (theo giả thiết);\\\\*
            $\\widehat{MBC} = \\widehat{NEF} = %s^\\circ$ (chứng minh trên);\\\\*
            $BC = EF = %s\\text{ cm}$ (theo giả thiết).\\\\*
            Vậy $\\Delta MBC = \\Delta NEF$ (c.g.c). Suy ra $NF = MC = %s\\text{ cm}$ (hai cạnh tương ứng).
            \\end{enumEX}'''
            % (ang_A, ang_B, ang_C, ang_A, ang_B, ang_C, ang_C, ang_B, len_BC, ang_C, ang_B, 180 - ang_B, ang_B, 180 - ang_B, len_BM, 180 - ang_B, len_BC, len_MC)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
