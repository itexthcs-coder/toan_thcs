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

def bt_dang1_p4_b4_c9_hh8(self):
    # Dạng 1: Hệ thức hình chiếu và đường cao trong tam giác vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_so = [(6, 8, 10), (9, 12, 15), (12, 16, 20), (5, 12, 13), (8, 15, 17)]
        ab, ac, bc = random.choice(bo_so)
        ah = Fraction(ab * ac, bc)
        ad = Fraction(ab * ab, bc)
        ae = Fraction(ac * ac, bc)
        s_adhe = ad * ae
        ti_so_s = Fraction(ab * ac, bc * bc) ** 2

        s_ab = fmt_vn(ab)
        s_ac = fmt_vn(ac)
        s_bc = fmt_vn(bc)
        s_ah = fmt_vn(ah)
        s_ad = fmt_vn(ad)
        s_ae = fmt_vn(ae)
        s_sadhe = fmt_vn(s_adhe)
        s_tisos = fmt_vn(ti_so_s)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,3);\n'
            '\\coordinate (B) at (-2.2,0);\n'
            '\\coordinate (C) at (3.8,0);\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (D) at ($(A)!(H)!(B)$);\n'
            '\\coordinate (E) at ($(A)!(H)!(C)$);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (H)--(D) (H)--(E) (D)--(E);\n'
            '\\draw (A) rectangle ($(A)+(0.22,-0.22)$);\n'
            '\\draw (H) rectangle ($(H)+(0.22,0.22)$);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\fill (E) circle (1pt) node[above right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ vuông tại $A$ ($AB < AC$), kẻ đường cao $AH$ ($H \\in BC$). Gọi $D$ và $E$ lần lượt là hình chiếu vuông góc của $H$ trên $AB$ và $AC$.\\\\
a) Chứng minh rằng $\\Delta ADE \\backsim \\Delta ACB$.\\\\
b) Biết $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Tính diện tích tứ giác $ADHE$ và tỉ số diện tích của $\\Delta ADE$ với $\\Delta ABC$.'''
            % (s_ab, s_ac)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Xét tứ giác $ADHE$ có $\\widehat{DAE} = 90^\\circ$ (do $\\Delta ABC$ vuông tại $A$), $\\widehat{ADH} = 90^\\circ$ (do $HD \\perp AB$) và $\\widehat{AEH} = 90^\\circ$ (do $HE \\perp AC$).\\\\
Suy ra tứ giác $ADHE$ là hình chữ nhật, do đó $AE = DH$ và $AD = EH$.\\\\
Xét hai tam giác vuông $\\Delta AHD$ (vuông tại $D$) và $\\Delta ABC$ (vuông tại $A$) có góc nhọn $\\widehat{HAD}$ chung.\\\\
Suy ra $\\Delta AHD \\backsim \\Delta ABC$ (một cặp góc nhọn bằng nhau), suy ra $\\dfrac{AD}{AC} = \\dfrac{AH}{BC}$ và $\\dfrac{DH}{AB} = \\dfrac{AH}{BC}$.\\\\
Vì $AE = DH$ nên ta có $\\dfrac{AE}{AB} = \\dfrac{AD}{AC}$.\\\\
Xét $\\Delta ADE$ và $\\Delta ACB$ có $\\widehat{DAE} = \\widehat{CAB} = 90^\\circ$ và $\\dfrac{AD}{AC} = \\dfrac{AE}{AB}$.\\\\
Vậy $\\Delta ADE \\backsim \\Delta ACB$ (hai cạnh góc vuông tỉ lệ).
\\item Áp dụng định lí Pythagore cho $\\Delta ABC$ vuông tại $A$, ta có:\\\\
$BC^2 = AB^2 + AC^2 = %s^2 + %s^2 = %s \\Rightarrow BC = %s\\text{ (cm)}$.\\\\
Vì $\\Delta HBA \\backsim \\Delta ABC$ (góc nhọn $\\widehat{B}$ chung) nên $\\dfrac{AH}{AC} = \\dfrac{AB}{BC} \\Rightarrow AH = \\dfrac{AB \\cdot AC}{BC} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (cm)}$.\\\\
Tương tự, từ $\\Delta AHD \\backsim \\Delta ABC$, ta có:\\\\
$AD = \\dfrac{AB \\cdot AH}{BC} = %s\\text{ (cm)}$ và $AE = DH = \\dfrac{AC \\cdot AH}{BC} = %s\\text{ (cm)}$.\\\\
Diện tích hình chữ nhật $ADHE$ là:\\\\
$S_{ADHE} = AD \\cdot AE = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Vì $\\Delta ADE \\backsim \\Delta ACB$ theo tỉ số đồng dạng $k = \\dfrac{AD}{AC} = \\dfrac{AH}{BC} = \\dfrac{%s}{%s}$ nên tỉ số diện tích của $\\Delta ADE$ và $\\Delta ABC$ là:\\\\
$\\dfrac{S_{\\Delta ADE}}{S_{\\Delta ABC}} = k^2 = %s$.
\\end{enumEX}'''
            % (hinh_ve, s_ab, s_ac, ab*ab + ac*ac, s_bc, s_ab, s_ac, s_bc, s_ah, s_ad, s_ae, s_ad, s_ae, s_sadhe, s_ah, s_bc, s_tisos)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
