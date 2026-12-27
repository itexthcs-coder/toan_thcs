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


def bt_dang19_p3_b2_c6_ds6(self):
    # Dạng 19: So sánh vận tốc của hai bạn bằng phân số, viết vận tốc lớn hơn/nhỏ hơn sang thập phân (TikZ)
    while True:
        b1 = random.choice([4, 5, 10])
        q1 = random.randint(3, 8)
        r1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        v1 = Fraction(q1 * b1 + r1, b1)
        k1 = random.randint(2, 4)
        s1, t1 = v1.numerator * k1, v1.denominator * k1

        b2 = random.choice([x for x in [4, 5, 10] if x != b1])
        q2 = random.randint(3, 8)
        r2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        v2 = Fraction(q2 * b2 + r2, b2)
        k2 = random.randint(2, 4)
        s2, t2 = v2.numerator * k2, v2.denominator * k2

        if v1 != v2 and abs(v1 - v2) <= Fraction(3, 2):
            ask = random.choice(['nhanh hơn', 'chậm hơn'])
            target_v = max(v1, v2) if ask == 'nhanh hơn' else min(v1, v2)
            dec_val = Decimal(target_v.numerator) / Decimal(target_v.denominator)
            s = format(dec_val.normalize(), 'f')
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            kq_str = s.replace('.', ',')
            if len(kq_str) <= 4:
                break

    mc = math.lcm(v1.denominator, v2.denominator)
    n1 = v1.numerator * (mc // v1.denominator)
    n2 = v2.numerator * (mc // v2.denominator)
    sym_v = '>' if v1 > v2 else '<'
    winner = ('An' if v1 > v2 else 'Bình') if ask == 'nhanh hơn' else ('Bình' if v1 > v2 else 'An')

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[->, line width=1.1pt] (0,1.0)--(6.2,1.0);\n'
        '\\draw[line width=1pt] (0,0.88)--(0,1.12);\n'
        '\\node[left] at (-0.1,1.0) {An};\n'
        '\\node[above] at (3.0,1.08) {$%s\\text{ km}$ trong $%s$ giờ};\n'
        '\\draw[->, line width=1.1pt] (0,0.0)--(6.2,0.0);\n'
        '\\draw[line width=1pt] (0,-0.12)--(0,0.12);\n'
        '\\node[left] at (-0.1,0.0) {Bình};\n'
        '\\node[above] at (3.0,0.08) {$%s\\text{ km}$ trong $%s$ giờ};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (s1, t1, s2, t2)
    )

    noidungcauhoi = ('''Trong một buổi luyện tập đi bộ, bạn An đi được $%s\\text{ km}$ trong $%s$ giờ; bạn Bình đi được $%s\\text{ km}$ trong $%s$ giờ (như sơ đồ minh họa).\\\\
%s
So sánh vận tốc đi bộ của hai bạn, vận tốc của bạn đi %s bằng bao nhiêu ki-lô-mét trên giờ (viết dưới dạng số thập phân dùng dấu phẩy)?''' % (s1, t1, s2, t2, tikz, ask))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Vận tốc của bạn An là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ (km/giờ)}$; vận tốc của bạn Bình là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ (km/giờ)}$.\\\\
Quy đồng về mẫu số chung $%s$:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$ nên bạn %s đi %s với vận tốc $\\dfrac{%s}{%s} = %s\\text{ (km/giờ)}$.\\\\
Vậy đáp án là $%s$.'''
               % (s1, t1, v1.numerator, v1.denominator,
                  s2, t2, v2.numerator, v2.denominator,
                  mc,
                  v1.numerator, v1.denominator, n1, mc,
                  v2.numerator, v2.denominator, n2, mc,
                  n1, mc, sym_v, n2, mc, winner, ask,
                  target_v.numerator, target_v.denominator, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
