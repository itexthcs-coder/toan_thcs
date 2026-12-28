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


def bt_dang20_p3_b3_c6_ds6(self):
    # Dạng 20: Bài toán thực tế tính độ dài cạnh thứ ba mảnh đất tam giác từ chu vi P và hai cạnh (TikZ)
    while True:
        P = random.choice([9, 10, 11, 12])
        b1, b2 = random.sample([4, 5, 10, 20], 2)
        c1 = Fraction(random.randint(2 * b1 + 1, 3 * b1 + 2), b1)
        diff = Fraction(random.randint(1, b2 - 1), b2)
        c2 = c1 + diff
        c3 = Fraction(P, 1) - c1 - c2
        dec_val = Decimal(c3.numerator) / Decimal(c3.denominator)
        s = format(dec_val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        kq_str = s.replace('.', ',')
        if (c1.denominator > 1 and diff.denominator > 1 and c2.denominator > 1 and c3 > 1 and c3.denominator > 1
                and c1 + c2 > c3 and c1 + c3 > c2 and c2 + c3 > c1
                and len(kq_str) <= 4 and float(c3) <= 9.99):
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\coordinate (A) at (1.5,2.3);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.6,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\node[above left] at (0.75,1.15) {$\\dfrac{%s}{%s}\\text{ m}$};\n'
        '\\node[above right] at (3.05,1.15) {Cạnh 2};\n'
        '\\node[below] at (2.3,-0.1) {Cạnh 3: ? m};\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (c1.numerator, c1.denominator)
    )

    noidungcauhoi = ('''Một mảnh đất hình tam giác $ABC$ có chu vi bằng $%s\\text{ m}$ (như hình vẽ). Biết cạnh $AB$ dài $\\dfrac{%s}{%s}\\text{ m}$, cạnh $AC$ dài hơn cạnh $AB$ là $\\dfrac{%s}{%s}\\text{ m}$.\\\\
%s
Độ dài cạnh $BC$ bằng bao nhiêu mét (viết dưới dạng số thập phân dùng dấu phẩy)?''' % (P, c1.numerator, c1.denominator, diff.numerator, diff.denominator, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Độ dài cạnh $AC$ là: $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ (m)}$.\\\\
Độ dài cạnh $BC$ là:\\\\
$%s - \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) = %s - \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\text{ (m)}$.\\\\
Vậy đáp án là $%s$.''' % (
        c1.numerator, c1.denominator, diff.numerator, diff.denominator, c2.numerator, c2.denominator,
        P, c1.numerator, c1.denominator, c2.numerator, c2.denominator, P, (c1 + c2).numerator, (c1 + c2).denominator,
        c3.numerator, c3.denominator, kq_str, kq_str
    ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
