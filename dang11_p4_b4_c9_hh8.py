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

def bt_dang11_p4_b4_c9_hh8(self):
    # Dạng 11: Hình chữ nhật và chứng minh vuông góc bằng đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(2, 5)
        ad = 2 * k
        ab = 3 * k
        am = 2 * k
        mb = k
        be = k
        ec = ad - be
        s_abcd = ab * ad
        s_dam = Fraction(ad * am, 2)
        s_mbe = Fraction(mb * be, 2)
        s_dce = Fraction(ab * ec, 2)
        s_dme = s_abcd - s_dam - s_mbe - s_dce

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,2.8);\n'
            '\\coordinate (B) at (4.2,2.8);\n'
            '\\coordinate (C) at (4.2,0);\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (M) at (2.8,2.8);\n'
            '\\coordinate (E) at (4.2,1.4);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (D)--(M)--(E)--cycle;\n'
            '\\draw (A) rectangle ($(A)+(0.22,-0.22)$);\n'
            '\\draw (B) rectangle ($(B)+(-0.22,-0.22)$);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho hình chữ nhật $ABCD$ có $AD = %s\\text{ cm}$, $AB = %s\\text{ cm}$. Trên cạnh $AB$ lấy điểm $M$ sao cho $AM = %s\\text{ cm}$, trên cạnh $BC$ lấy điểm $E$ sao cho $BE = %s\\text{ cm}$.\\\\
a) Chứng minh rằng $\\Delta DAM \\backsim \\Delta MBE$, từ đó suy ra $DM \\perp ME$.\\\\
b) Tính diện tích $\\Delta DME$.'''
            % (ad, ab, am, be)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Ta có $MB = AB - AM = %s - %s = %s\\text{ (cm)}$.\\\\
Xét hai tam giác vuông $\\Delta DAM$ (vuông tại $A$) và $\\Delta MBE$ (vuông tại $B$) có:\\\\
$\\dfrac{DA}{MB} = \\dfrac{%s}{%s} = 2$ và $\\dfrac{AM}{BE} = \\dfrac{%s}{%s} = 2$.\\\\
Suy ra $\\dfrac{DA}{MB} = \\dfrac{AM}{BE}$, do đó $\\Delta DAM \\backsim \\Delta MBE$ (hai cạnh góc vuông tỉ lệ).\\\\
Từ đó suy ra $\\widehat{ADM} = \\widehat{BME}$.\\\\
Trong $\\Delta DAM$ vuông tại $A$ có $\\widehat{ADM} + \\widehat{AMD} = 90^\\circ$, suy ra $\\widehat{BME} + \\widehat{AMD} = 90^\\circ$.\\\\
Do đó $\\widehat{DME} = 180^\\circ - (\\widehat{AMD} + \\widehat{BME}) = 180^\\circ - 90^\\circ = 90^\\circ$. Vậy $DM \\perp ME$.
\\item Diện tích hình chữ nhật $ABCD$ là $S_{ABCD} = AB \\cdot AD = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Ta có $EC = BC - BE = %s - %s = %s\\text{ (cm)}$.\\\\
Diện tích các tam giác vuông bao quanh $\\Delta DME$ là:\\\\
$S_{\\Delta DAM} = \\dfrac{1}{2} DA \\cdot AM = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$;\\\\
$S_{\\Delta MBE} = \\dfrac{1}{2} MB \\cdot BE = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$;\\\\
$S_{\\Delta DCE} = \\dfrac{1}{2} DC \\cdot EC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Vậy diện tích $\\Delta DME$ là:\\\\
$S_{\\Delta DME} = S_{ABCD} - (S_{\\Delta DAM} + S_{\\Delta MBE} + S_{\\Delta DCE}) = %s - (%s + %s + %s) = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}'''
            % (hinh_ve, ab, am, mb, ad, mb, am, be, ab, ad, s_abcd, ad, be, ec,
               ad, am, fmt_vn(s_dam), mb, be, fmt_vn(s_mbe), ab, ec, fmt_vn(s_dce),
               s_abcd, fmt_vn(s_dam), fmt_vn(s_mbe), fmt_vn(s_dce), fmt_vn(s_dme))
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
