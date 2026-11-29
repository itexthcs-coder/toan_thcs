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

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.denominator in (2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100):
            s = f"{float(val):g}".replace('.', ',')
            return s
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    if isinstance(val, (float, Decimal)):
        s = f"{val:g}".replace('.', ',')
        return s
    return str(val)

def bt_dang15_p4_b4_c9_hh8(self):
    # Dạng 15: Tia phân giác góc ngoài tại đỉnh góc vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(2, 5)
        ab = 3 * k
        ac = 4 * k

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,2.4);\n'
            '\\coordinate (C) at (3.2,0);\n'
            '\\coordinate (H) at (-1.2,1.2);\n'
            '\\coordinate (K) at (1.6,-1.6);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle ($(A)!1.3!(H)$)--($(A)!1.3!(K)$) (B)--(H) (C)--(K);\n'
            '\\draw (A) rectangle ($(A)+(0.22,0.22)$);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (H) circle (1pt) node[left] {$H$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ vuông tại $A$ ($AB < AC$). Đường thẳng $d$ là tia phân giác góc ngoài tại đỉnh $A$ của $\\Delta ABC$. Kẻ $BH \\perp d$ tại $H$ và $CK \\perp d$ tại $K$.\\\\
a) Chứng minh $\\Delta AHB \\backsim \\Delta CKA$.\\\\
b) Biết $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Tính độ dài đoạn thẳng $HK$.'''
            % (ab, ac)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $\\Delta ABC$ vuông tại $A$ nên góc ngoài tại đỉnh $A$ có số đo bằng $180^\\circ - 90^\\circ = 90^\\circ$.\\\\
Do $d$ là tia phân giác của góc ngoài tại đỉnh $A$ nên $\\widehat{BAH} = \\widehat{CAK} = \\dfrac{90^\\circ}{2} = 45^\\circ$.\\\\
Xét hai tam giác vuông $\\Delta AHB$ (vuông tại $H$) và $\\Delta CKA$ (vuông tại $K$) có:\\\\
$\\widehat{BAH} = \\widehat{CAK} = 45^\\circ$.\\\\
Vậy $\\Delta AHB \\backsim \\Delta CKA$ (một cặp góc nhọn bằng nhau).
\\item Trong $\\Delta AHB$ vuông tại $H$ có $\\widehat{BAH} = 45^\\circ$ nên $\\Delta AHB$ vuông cân tại $H \\Rightarrow AH = BH$.\\\\
Áp dụng định lí Pythagore cho $\\Delta AHB$: $AH^2 + BH^2 = AB^2 \\Rightarrow 2AH^2 = %s^2 \\Rightarrow AH = \\dfrac{%s\\sqrt{2}}{2}\\text{ (cm)}$.\\\\
Tương tự, $\\Delta CKA$ vuông cân tại $K$ nên $AK = CK = \\dfrac{AC\\sqrt{2}}{2} = \\dfrac{%s\\sqrt{2}}{2}\\text{ (cm)}$.\\\\
Vì $H$ và $K$ nằm về hai phía của điểm $A$ trên đường thẳng $d$ nên độ dài đoạn thẳng $HK$ là:\\\\
$HK = AH + AK = \\dfrac{%s\\sqrt{2}}{2} + \\dfrac{%s\\sqrt{2}}{2} = \\dfrac{%s\\sqrt{2}}{2}\\text{ (cm)}$.
\\end{enumEX}'''
            % (hinh_ve, ab, ab, ac, ab, ac, ab + ac)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
