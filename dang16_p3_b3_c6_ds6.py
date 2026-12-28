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


def bt_dang16_p3_b3_c6_ds6(self):
    # Dạng 16: Bài toán sửa đoạn đường L km qua 3 ngày (Ngày 2 hơn Ngày 1 c/d km) -> tính Ngày 3 dạng thập phân (TikZ)
    while True:
        L = random.choice([6, 7, 8, 9])
        b1, b2 = random.sample([4, 5, 10, 20], 2)
        d1 = Fraction(random.randint(b1 + 1, 2 * b1 + 1), b1)
        diff12 = Fraction(random.randint(1, b2 - 1), b2)
        d2 = d1 + diff12
        d3 = Fraction(L, 1) - d1 - d2
        dec_val = Decimal(d3.numerator) / Decimal(d3.denominator)
        s = format(dec_val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        kq_str = s.replace('.', ',')
        if d1.denominator > 1 and diff12.denominator > 1 and d2.denominator > 1 and d3 > Fraction(1, 2) and d3.denominator > 1 and len(kq_str) <= 4 and float(d3) <= 9.99:
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1.2pt] (0,0)--(10.2,0);\n'
        '\\draw[line width=1pt] (0,-0.15)--(0,0.15) (3.4,-0.15)--(3.4,0.15) (7.2,-0.15)--(7.2,0.15) (10.2,-0.15)--(10.2,0.15);\n'
        '\\node[above] at (1.7,0.12) {Ngày 1: $\\dfrac{%s}{%s}$ km};\n'
        '\\node[above] at (5.3,0.12) {Ngày 2: nhiều hơn};\n'
        '\\node[above] at (8.7,0.12) {Ngày 3: ? km};\n'
        '\\draw[<->, thin] (0,-0.45)--(10.2,-0.45) node[midway, below] {Tổng chiều dài: $%s$ km};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (d1.numerator, d1.denominator, L)
    )

    noidungcauhoi = ('''Một đội công nhân sửa xong một đoạn đường dài $%s\\text{ km}$ trong $3$ ngày. Ngày thứ nhất đội sửa được $\\dfrac{%s}{%s}\\text{ km}$, ngày thứ hai đội sửa được nhiều hơn ngày thứ nhất $\\dfrac{%s}{%s}\\text{ km}$ (như sơ đồ minh họa).\\\\
%s
Hỏi ngày thứ ba đội sửa được bao nhiêu ki-lô-mét đường (viết dưới dạng số thập phân dùng dấu phẩy)?''' % (L, d1.numerator, d1.denominator, diff12.numerator, diff12.denominator, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Quãng đường sửa được trong ngày thứ hai là:\\\\
$\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ (km)}$.\\\\
Quãng đường sửa được trong ngày thứ ba là:\\\\
$%s - \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) = %s - \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\text{ (km)}$.\\\\
Vậy đáp án là $%s$.''' % (
        d1.numerator, d1.denominator, diff12.numerator, diff12.denominator, d2.numerator, d2.denominator,
        L, d1.numerator, d1.denominator, d2.numerator, d2.denominator, L, (d1 + d2).numerator, (d1 + d2).denominator,
        d3.numerator, d3.denominator, kq_str, kq_str
    ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
