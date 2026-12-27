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


def bt_dang16_p3_b2_c6_ds6(self):
    # Dạng 16: Bài toán thực tế thống kê rừng tự nhiên và rừng trồng ở hai khu vực (TikZ)
    while True:
        S_A = random.choice([40, 48, 50, 60, 72, 80, 90])
        S_B = random.choice([30, 36, 45, 50, 60, 75])
        if S_A == S_B:
            continue
        pA = random.randint(12, S_A - 12)
        pB = random.randint(10, S_B - 10)
        fA = Fraction(S_A - pA, S_A)
        fB = Fraction(S_B - pB, S_B)
        if fA != fB and fA.denominator <= 20 and fB.denominator <= 20:
            break

    plant_A = S_A - pA
    plant_B = S_B - pB
    bigger_fr = fA if fA > fB else fB
    bigger_name = 'A' if fA > fB else 'B'
    mc = math.lcm(fA.denominator, fB.denominator)
    mA = fA.numerator * (mc // fA.denominator)
    mB = fB.numerator * (mc // fB.denominator)
    sym_ab = '>' if fA > fB else '<'
    ans_val = bigger_fr.numerator + bigger_fr.denominator
    kq_str = str(ans_val)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\fill[black!22] (0,1.2) rectangle (3.6,1.8);\n'
        '\\draw[line width=1pt] (0,1.2) rectangle (7.4,1.8);\n'
        '\\node[left] at (-0.2,1.5) {Khu $A$};\n'
        '\\node at (1.8,1.5) {Tự nhiên: $%s$};\n'
        '\\node at (5.5,1.5) {Rừng trồng: $%s$};\n'
        '\\fill[black!22] (0,0.0) rectangle (3.6,0.6);\n'
        '\\draw[line width=1pt] (0,0.0) rectangle (7.4,0.6);\n'
        '\\node[left] at (-0.2,0.3) {Khu $B$};\n'
        '\\node at (1.8,0.3) {Tự nhiên: $%s$};\n'
        '\\node at (5.5,0.3) {Rừng trồng: $%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (pA, plant_A, pB, plant_B)
    )

    noidungcauhoi = ('''Số liệu diện tích đất có rừng (đơn vị: nghìn héc-ta) của hai khu vực $A$ và $B$ được minh họa như sơ đồ dưới đây (Khu $A$ có tổng diện tích $%s$ nghìn héc-ta, Khu $B$ có tổng diện tích $%s$ nghìn héc-ta).\\\\
%s
Viết phân số tối giản $\\dfrac{a}{b}$ biểu thị tỉ số giữa diện tích rừng trồng và tổng diện tích đất có rừng tại khu vực có tỉ lệ diện tích rừng trồng lớn hơn. Tổng $a + b$ bằng bao nhiêu?''' % (S_A, S_B, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Phân số tối giản biểu thị tỉ số giữa diện tích rừng trồng và tổng diện tích đất có rừng:\\\\
- Khu vực $A$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
- Khu vực $B$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Quy đồng hai phân số về mẫu chung $%s$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$ nên khu vực $%s$ có tỉ lệ diện tích rừng trồng lớn hơn, ứng với phân số tối giản $\\dfrac{%s}{%s}$.\\\\
Tổng $a + b = %s + %s = %s$.\\\\
Vậy đáp án là $%s$.'''
               % (plant_A, S_A, fA.numerator, fA.denominator,
                  plant_B, S_B, fB.numerator, fB.denominator,
                  mc, fA.numerator, fA.denominator, mA, mc, fB.numerator, fB.denominator, mB, mc,
                  mA, mc, sym_ab, mB, mc, bigger_name, bigger_fr.numerator, bigger_fr.denominator,
                  bigger_fr.numerator, bigger_fr.denominator, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
