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
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D


def bt_dang13_p4_b5_c9_hh8(self):
    # Dạng 13: Bài toán đồng dạng trong hình thang vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        triples = [(4, 9, 6), (2, 8, 4), (4, 16, 8), (9, 16, 12)]
        ab, cd, ad = random.choice(triples)
        bd_str = latex(sqrt(ab*ab + ad*ad))
        ac_str = latex(sqrt(ad*ad + cd*cd))

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (4.5,0);\n'
            '\\coordinate (A) at (0,3);\n'
            '\\coordinate (B) at (2,3);\n'
            '\\coordinate (O) at (intersection of A--C and B--D);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (A)--(C) (B)--(D);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (O) circle (1pt) node[above] {$O$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hình thang $ABCD$ vuông tại $A$ và $D$, có đáy nhỏ $AB = %s\\text{ cm}$, đáy lớn $CD = %s\\text{ cm}$ và cạnh bên $AD = %s\\text{ cm}$.\\\n'
            'a) Chứng minh hai tam giác vuông $\\Delta ABD$ và $\\Delta DAC$ đồng dạng với nhau.\\\n'
            'b) Gọi $O$ là giao điểm của hai đường chéo $AC$ và $BD$. Chứng minh $BD \\perp AC$ và tính độ dài các đường chéo $BD, AC$.\n%s'
            % (ab, cd, ad, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta ABD$ (vuông tại $A$) và $\\Delta DAC$ (vuông tại $D$), ta có:\\\n'
            '$\\frac{AB}{DA} = \\frac{%s}{%s}$ và $\\frac{AD}{DC} = \\frac{%s}{%s}$.\\\n'
            'Ta thấy $AB \\cdot DC = %s \\cdot %s = %s = %s^2 = AD^2 \\Rightarrow \\frac{AB}{DA} = \\frac{AD}{DC}$.\\\n'
            'Vậy $\\Delta ABD \\backsim \\Delta DAC$ (hai cạnh góc vuông tỉ lệ).\n'
            '\\item Từ $\\Delta ABD \\backsim \\Delta DAC$ suy ra $\\widehat{ABD} = \\widehat{DAC}$.\\\n'
            'Trong $\\Delta ABD$ vuông tại $A$, ta có: $\\widehat{ABD} + \\widehat{ADB} = 90^\\circ$.\\\n'
            'Thay $\\widehat{ABD} = \\widehat{DAC}$ (tức $\\widehat{OAD}$) ta được $\\widehat{OAD} + \\widehat{ODA} = 90^\\circ$.\\\n'
            'Xét $\\Delta AOD$ có $\\widehat{AOD} = 180^\\circ - (\\widehat{OAD} + \\widehat{ODA}) = 90^\\circ$, suy ra $BD \\perp AC$.\\\n'
            'Áp dụng định lí Pythagore cho các tam giác vuông $\\Delta ABD$ và $\\Delta DAC$:\\\n'
            '$BD = \\sqrt{AB^2 + AD^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$; \\; '
            '$AC = \\sqrt{AD^2 + DC^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
            % (
                ab, ad, ad, cd, ab, cd, ab*cd, ad,
                ab, ad, bd_str, ad, cd, ac_str
            )
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
