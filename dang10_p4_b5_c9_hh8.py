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


def bt_dang10_p4_b5_c9_hh8(self):
    # Dạng 10: Vận dụng định lí Pythagore đảo và đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        scale_t = random.choice([1, 2])
        ab = 15 * scale_t
        ac = 20 * scale_t
        bc = 25 * scale_t
        bh = 9 * scale_t
        hc = 16 * scale_t
        ah = 12 * scale_t
        # Chọn HD = BH * HC / AH = 9 * 16 / 12 = 12 * scale_t để góc BDC = 90 độ và tam giác BHD ~ AHC (c.g.c: BH/AH = HD/HC = 3/4)
        hd = 12 * scale_t

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (A) at (1.8,2.4);\n'
            '\\coordinate (H) at (1.8,0);\n'
            '\\coordinate (D) at (1.8,-2.4);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (A)--(D) (B)--(D) (C)--(D);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[above right] {$H$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ có độ dài ba cạnh $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. '
            'Kẻ đường cao $AH$. Trên tia đối của tia $HA$ lấy điểm $D$ sao cho $HD = %s\\text{ cm}$.\\\n'
            'a) Chứng minh $\\Delta ABC$ vuông tại $A$ và tính độ dài các đoạn thẳng $AH, BH, CH$.\\\n'
            'b) Chứng minh $\\Delta BHD \\backsim \\Delta AHC$ và tính số đo góc $\\widehat{BDC}$.\n%s'
            % (ab, ac, bc, hd, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Ta có $AB^2 + AC^2 = %s^2 + %s^2 = %s + %s = %s = %s^2 = BC^2$.\\\n'
            'Theo định lí Pythagore đảo, $\\Delta ABC$ vuông tại $A$.\\\n'
            'Vì $\\Delta AHB \\backsim \\Delta CAB$ (góc nhọn $\\widehat{B}$ chung) nên:\\\n'
            '$AH = \\frac{AB \\cdot AC}{BC} = \\frac{%s \\cdot %s}{%s} = %s\\text{ cm}$; \\; '
            '$BH = \\frac{AB^2}{BC} = \\frac{%s^2}{%s} = %s\\text{ cm}$; \\; '
            '$CH = BC - BH = %s - %s = %s\\text{ cm}$.\n'
            '\\item Xét hai tam giác vuông $\\Delta BHD$ và $\\Delta AHC$ (cùng vuông tại $H$), ta có:\\\n'
            '$\\frac{BH}{AH} = \\frac{%s}{%s} = \\frac{3}{4}$ và $\\frac{HD}{HC} = \\frac{%s}{%s} = \\frac{3}{4}$.\\\n'
            'Suy ra $\\frac{BH}{AH} = \\frac{HD}{HC}$, do đó $\\Delta BHD \\backsim \\Delta AHC$ (hai cạnh góc vuông tỉ lệ).\\\n'
            'Từ đó suy ra $\\widehat{HBD} = \\widehat{HAC}$ và $\\widehat{HDB} = \\widehat{HCA}$.\\\n'
            'Tương tự, $\\frac{CH}{DH} = \\frac{%s}{%s} = \\frac{4}{3}$ và $\\frac{AH}{BH} = \\frac{%s}{%s} = \\frac{4}{3}$ nên $\\Delta CHD \\backsim \\Delta AHB$ (hai cạnh góc vuông tỉ lệ), suy ra $\\widehat{HDC} = \\widehat{HBA}$.\\\n'
            'Do đó: $\\widehat{BDC} = \\widehat{HDB} + \\widehat{HDC} = \\widehat{HCA} + \\widehat{HBA} = 90^\\circ$ (vì $\\Delta ABC$ vuông tại $A$).\\\n'
            'Vậy $\\widehat{BDC} = 90^\\circ$.\n'
            '\\end{enumEX}'
            % (
                ab, ac, ab*ab, ac*ac, bc*bc, bc,
                ab, ac, bc, ah,
                ab, bc, bh,
                bc, bh, hc,
                bh, ah, hd, hc,
                hc, hd, ah, bh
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
