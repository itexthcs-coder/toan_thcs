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


def bt_dang3_p3_b3_c6_ds6(self):
    # Dạng 3: Tìm số nguyên x ở tử số thỏa mãn (x - k)/m + a/b = c/d (hoặc -)
    while True:
        b, d = random.sample([3, 4, 5, 6, 8, 10], 2)
        mc = math.lcm(b, d)
        if mc > 40:
            continue
        a = random.choice([i for i in range(-b + 1, b) if i != 0 and math.gcd(abs(i), b) == 1])
        c = random.choice([i for i in range(-d + 1, d) if i != 0 and math.gcd(abs(i), d) == 1])
        sign = random.choice(['+', '-'])
        rhs = Fraction(c, d) - Fraction(a, b) if sign == '+' else Fraction(c, d) + Fraction(a, b)
        if rhs == 0:
            continue
        t = random.choice([1, 2, 3])
        m = rhs.denominator * t
        k = random.choice([i for i in range(-12, 13) if i != 0])
        x_val = k + rhs.numerator * t
        if m <= 48 and -99 <= x_val <= 99:
            break

    lhs_str = 'x - %s' % k if k > 0 else 'x + %s' % (-k)
    kq_str = str(x_val)

    noidungcauhoi = ('''Tìm số nguyên $x$ thỏa mãn $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.''' % (lhs_str, m, sign, a, b, c, d))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    opp_op = '-' if sign == '+' else '+'
    loigiai = ('''Ta có: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s} %s \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Quy đồng mẫu số hai vế về $%s$ (hoặc nhân chéo):\\\\
$(%s) \\cdot %s = (%s) \\cdot %s \\Rightarrow %s = %s$.\\\\
Suy ra $x = %s %s %s = %s$.\\\\
Vậy đáp án là $%s$.''' % (
        lhs_str, m, c, d, opp_op, a, b, rhs.numerator, rhs.denominator,
        m,
        lhs_str, rhs.denominator, rhs.numerator, m, lhs_str, rhs.numerator * t,
        rhs.numerator * t, '+' if k > 0 else '-', abs(k), kq_str, kq_str
    ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
