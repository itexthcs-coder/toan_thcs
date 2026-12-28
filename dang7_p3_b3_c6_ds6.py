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


def bt_dang7_p3_b3_c6_ds6(self):
    # Dạng 7: Tam giác tổng không đổi (3 cạnh có tổng bằng S), tìm phân số ở dấu "?" dạng số thập phân (TikZ)
    while True:
        b = random.choice([4, 5, 10])
        S = Fraction(random.choice([3, 4, 5]), 1)
        # Canh 1: v1 + m1 + v2 = S; Canh 2: v2 + m2 + v3 = S
        v1 = Fraction(random.randint(1, 2 * b - 1), b)
        v2 = Fraction(random.randint(1, 2 * b - 1), b)
        m1 = S - v1 - v2
        m2 = Fraction(random.randint(1, 2 * b - 1), b)
        v3 = S - v2 - m2
        dec_val = Decimal(v3.numerator) / Decimal(v3.denominator)
        s = format(dec_val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        kq_str = s.replace('.', ',')
        if (m1 > 0 and v3 > 0 and v1.denominator > 1 and v2.denominator > 1 and m1.denominator > 1
                and m2.denominator > 1 and v3.denominator > 1 and len(kq_str) <= 4 and float(v3) < 9.99):
            break

    # Ve tam giac deu co 6 vong tron: 3 dinh v1 (tren), v2 (trai), v3='?' (phai); giua: m1 (trai), m2 (day), m3 (phai)
    m3 = S - v1 - v3
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.88, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1pt] (0,0)--(2.2,3.6)--(4.4,0)--cycle;\n'
        '\\foreach \\px/\\py in {2.2/3.6, 1.1/1.8, 3.3/1.8, 0/0, 2.2/0, 4.4/0}{\n'
        '  \\fill[white] (\\px,\\py) circle (0.55cm);\n'
        '  \\draw[line width=1pt] (\\px,\\py) circle (0.55cm);\n'
        '}\n'
        '\\node at (2.2,3.6) {$\\dfrac{%s}{%s}$};\n'
        '\\node at (1.1,1.8) {$\\dfrac{%s}{%s}$};\n'
        '\\node at (3.3,1.8) {$\\dfrac{%s}{%s}$};\n'
        '\\node at (0,0) {$\\dfrac{%s}{%s}$};\n'
        '\\node at (2.2,0) {$\\dfrac{%s}{%s}$};\n'
        '\\node at (4.4,0) {$?$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (v1.numerator, v1.denominator, m1.numerator, m1.denominator, m3.numerator, m3.denominator,
           v2.numerator, v2.denominator, m2.numerator, m2.denominator)
    )

    noidungcauhoi = ('''Trong hình tam giác số dưới đây, tổng của ba số trên mỗi cạnh đều bằng nhau:\n%s\nSố thích hợp điền vào ô dấu $?$ viết dưới dạng số thập phân (dùng dấu phẩy) bằng bao nhiêu?''' % (tikz))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Tổng của ba số trên cạnh bên trái là:\\\\
$\\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = %s$.\\\\
Vì tổng ba số trên cạnh đáy (hoặc cạnh bên phải) cũng bằng $%s$, nên số ở ô dấu $?$ là:\\\\
$%s - \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) = \\dfrac{%s}{%s} = %s$.\\\\
Vậy đáp án là $%s$.''' % (
        v1.numerator, v1.denominator, m1.numerator, m1.denominator, v2.numerator, v2.denominator, S.numerator,
        S.numerator, S.numerator, v2.numerator, v2.denominator, m2.numerator, m2.denominator,
        v3.numerator, v3.denominator, kq_str, kq_str
    ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
