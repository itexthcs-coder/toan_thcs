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


def bt_dang20_p3_b2_c6_ds6(self):
    # Dạng 20: Bài toán thực tế so sánh đơn giá hai gói sản phẩm và tính đơn giá rẻ hơn (TikZ)
    while True:
        b1 = random.choice([4, 5, 10])
        u1 = Fraction(random.randint(4 * b1 + 1, 9 * b1 + b1 - 1), b1)
        k1 = random.choice([2, 3, 4])
        n1 = u1.denominator * k1
        p1 = u1.numerator * k1

        b2 = random.choice([x for x in [4, 5, 10, 20] if x != b1])
        u2 = Fraction(random.randint(4 * b2 + 1, 9 * b2 + b2 - 1), b2)
        k2 = random.choice([2, 3])
        n2 = u2.denominator * k2
        p2 = u2.numerator * k2

        if u1 != u2 and abs(u1 - u2) <= Fraction(3, 2) and 6 <= n1 <= 24 and 6 <= n2 <= 24 and n1 != n2:
            cheaper = min(u1, u2)
            dec_val = Decimal(cheaper.numerator) / Decimal(cheaper.denominator)
            s = format(dec_val.normalize(), 'f')
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            kq_str = s.replace('.', ',')
            if len(kq_str) <= 4:
                break

    mc = math.lcm(u1.denominator, u2.denominator)
    m1 = u1.numerator * (mc // u1.denominator)
    m2 = u2.numerator * (mc // u2.denominator)
    sym_u = '<' if u1 < u2 else '>'
    best_pack = 'Gói A' if u1 < u2 else 'Gói B'

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.8,1.5);\n'
        '\\node at (1.9,1.0) {\\textbf{Gói A}: $%s$ quyển};\n'
        '\\node at (1.9,0.45) {Giá: $%s$ nghìn đồng};\n'
        '\\draw[line width=1pt] (4.8,0) rectangle (8.6,1.5);\n'
        '\\node at (6.7,1.0) {\\textbf{Gói B}: $%s$ quyển};\n'
        '\\node at (6.7,0.45) {Giá: $%s$ nghìn đồng};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (n1, p1, n2, p2)
    )

    noidungcauhoi = ('''Tại một nhà sách, cùng một loại vở viết được đóng thành hai gói khuyến mãi như hình vẽ:\\\\
%s
Tính theo giá mỗi quyển vở, mua ở gói rẻ hơn thì giá một quyển vở là bao nhiêu nghìn đồng (viết dưới dạng số thập phân dùng dấu phẩy)?''' % (tikz))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Giá tiền mỗi quyển vở ở Gói A là: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (nghìn đồng).\\\\
Giá tiền mỗi quyển vở ở Gói B là: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (nghìn đồng).\\\\
Quy đồng về mẫu số chung $%s$:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$ nên mua ở %s rẻ hơn, với giá mỗi quyển là $\\dfrac{%s}{%s} = %s$ (nghìn đồng).\\\\
Vậy đáp án là $%s$.'''
               % (p1, n1, u1.numerator, u1.denominator,
                  p2, n2, u2.numerator, u2.denominator,
                  mc,
                  u1.numerator, u1.denominator, m1, mc,
                  u2.numerator, u2.denominator, m2, mc,
                  m1, mc, sym_u, m2, mc, best_pack,
                  cheaper.numerator, cheaper.denominator, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
