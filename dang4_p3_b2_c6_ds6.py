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


def bt_dang4_p3_b2_c6_ds6(self):
    # Dạng 4: Tổng tất cả số nguyên x thỏa mãn a/b < x/c < d/e (mẫu c cần quy đồng)
    while True:
        c = random.choice([3, 4, 5, 6])
        k = random.choice([2, 3, 4])
        M = c * k
        b_cands = [x for x in range(2, M) if M % x == 0 and x != c]
        e_cands = [x for x in range(2, M) if M % x == 0 and x != c]
        if not b_cands or not e_cands:
            continue
        b = random.choice(b_cands)
        e = random.choice(e_cands)
        if math.lcm(b, c, e) != M:
            continue
        a = random.randint(-2 * b + 1, -1)
        d = random.randint(1, 2 * e - 1)
        if math.gcd(abs(a), b) != 1 or math.gcd(d, e) != 1:
            continue
        L = a * (M // b)
        R = d * (M // e)
        xs = [xv for xv in range(-30, 31) if L < k * xv < R]
        if 3 <= len(xs) <= 8 and -99 <= sum(xs) <= 99:
            break

    S = sum(xs)
    kq_str = str(S)
    xs_str = '; '.join([str(xv) for xv in xs])
    sum_expr = ' + '.join(['(%s)' % xv if xv < 0 else str(xv) for xv in xs])

    noidungcauhoi = ('''Tính tổng tất cả các số nguyên $x$ thỏa mãn điều kiện $\\dfrac{%s}{%s} < \\dfrac{x}{%s} < \\dfrac{%s}{%s}$.''' % (a, b, c, d, e))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Quy đồng ba phân số về cùng mẫu số dương $\\text{BCNN}(%s, %s, %s) = %s$:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $\\dfrac{x}{%s} = \\dfrac{%sx}{%s}$; $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Từ $\\dfrac{%s}{%s} < \\dfrac{%sx}{%s} < \\dfrac{%s}{%s}$, suy ra $%s < %sx < %s$.\\\\
Vì $x$ là số nguyên nên $x \\in \\{%s\\}$.\\\\
Tổng các số nguyên $x$ tìm được là: $%s = %s$.\\\\
Vậy đáp án là $%s$.'''
               % (b, c, e, M,
                  a, b, L, M, c, k, M, d, e, R, M,
                  L, M, k, M, R, M, L, k, R,
                  xs_str, sum_expr, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
