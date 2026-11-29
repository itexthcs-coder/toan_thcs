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

def bt_dang10_p4_b4_c9_hh8(self):
    # Dạng 10: Tam giác vuông có đường cao và trung điểm hình chiếu
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([4, 6, 8, 10])
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,2.8);\n'
            '\\coordinate (B) at (-2.8,0);\n'
            '\\coordinate (C) at (2.8,0);\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (M) at (1.4,0);\n'
            '\\coordinate (D) at (2.8,-2.8);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (C)--(D) (A)--(D) (B)--(D);\n'
            '\\draw (H) rectangle ($(H)+(0.22,0.22)$);\n'
            '\\draw (C) rectangle ($(C)+(-0.22,-0.22)$);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below left] {$H$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\fill (D) circle (1pt) node[below right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ vuông tại $A$, đường cao $AH$ ($H \\in BC$). Gọi $M$ là trung điểm của đoạn thẳng $HC$. Từ $C$ kẻ đường thẳng vuông góc với $BC$ cắt tia $AM$ tại $D$.\\\\
a) Chứng minh $\\Delta AHM \\backsim \\Delta DCM$.\\\\
b) Giả sử $\\Delta ABC$ vuông cân tại $A$ có cạnh góc vuông $AB = %s\\text{ cm}$. Chứng minh $CD = AH$ và tính diện tích $\\Delta ABD$.'''
            % (a)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Xét hai tam giác vuông $\\Delta AHM$ (vuông tại $H$) và $\\Delta DCM$ (vuông tại $C$) có:\\\\
$\\widehat{AMH} = \\widehat{DMC}$ (hai góc đối đỉnh).\\\\
Do đó $\\Delta AHM \\backsim \\Delta DCM$ (một cặp góc nhọn bằng nhau).
\\item Vì $M$ là trung điểm của $HC$ nên $MH = MC$.\\\\
Từ $\\Delta AHM \\backsim \\Delta DCM$ suy ra $\\dfrac{AH}{DC} = \\dfrac{MH}{MC} = 1 \\Rightarrow CD = AH$.\\\\
Khi $\\Delta ABC$ vuông cân tại $A$ có $AB = AC = %s\\text{ cm}$ thì theo định lí Pythagore ta có:\\\\
$BC = \\sqrt{AB^2 + AC^2} = \\sqrt{%s^2 + %s^2} = %s\\sqrt{2}\\text{ (cm)}$.\\\\
Đường cao $AH$ đồng thời là đường trung tuyến ứng với cạnh huyền nên:\\\\
$AH = BH = HC = \\dfrac{BC}{2} = \\dfrac{%s\\sqrt{2}}{2}\\text{ (cm)}$, suy ra $CD = AH = \\dfrac{%s\\sqrt{2}}{2}\\text{ (cm)}$.\\\\
Ta có $S_{\\Delta ABD} = S_{\\Delta ABH} + S_{\\Delta AHD} + S_{\\Delta BHD}$.\\\\
Vì $AH \\perp BC$ và $CD \\perp BC$ nên $AH // CD$, do đó hai tam giác $\\Delta AHD$ và $\\Delta AHC$ có chung đáy $AH$ và cùng chiều cao bằng $HC$, suy ra $S_{\\Delta AHD} = S_{\\Delta AHC}$.\\\\
Tương tự, $S_{\\Delta BHD} = \\dfrac{1}{2} BH \\cdot CD = \\dfrac{1}{2} BH \\cdot AH = S_{\\Delta ABH}$.\\\\
Vậy $S_{\\Delta ABD} = S_{\\Delta ABH} + S_{\\Delta AHC} + S_{\\Delta ABH} = S_{\\Delta ABC} + S_{\\Delta ABH} = \\dfrac{3}{2} S_{\\Delta ABC} = \\dfrac{3}{2} \\cdot \\dfrac{1}{2} AB^2 = \\dfrac{3 \\cdot %s^2}{4} = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}'''
            % (hinh_ve, a, a, a, a, a, a, a, fmt_vn(Fraction(3 * a * a, 4)))
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
