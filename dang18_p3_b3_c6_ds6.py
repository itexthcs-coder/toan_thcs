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


def bt_dang18_p3_b3_c6_ds6(self):
    # Dạng 18: Bài toán chi tiêu quỹ lớp theo 3 phần phân số -> tính số tiền còn lại (nghìn đồng, TikZ)
    while True:
        b1, b2, b3 = random.sample([3, 4, 5, 6, 8, 10, 12], 3)
        mc = math.lcm(b1, b2, b3)
        if mc > 60:
            continue
        f1 = Fraction(1, b1)
        f2 = Fraction(1, b2)
        f3 = Fraction(1, b3)
        f_used = f1 + f2 + f3
        f_rem = Fraction(1, 1) - f_used
        if Fraction(1, 8) <= f_rem <= Fraction(1, 2) and f_rem.denominator > 1:
            k_mul = random.randint(10, 45)
            T = f_rem.denominator * k_mul
            R = f_rem.numerator * k_mul
            if 200 <= T <= 1800 and 50 <= R <= 950:
                break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\fill[black!22] (0,0) rectangle (2.3,1.0);\n'
        '\\fill[black!10] (2.3,0) rectangle (5.1,1.0);\n'
        '\\fill[black!30] (5.1,0) rectangle (7.4,1.0);\n'
        '\\draw[line width=1pt] (0,0) rectangle (9.6,1.0);\n'
        '\\draw[line width=0.8pt] (2.3,0)--(2.3,1.0) (5.1,0)--(5.1,1.0) (7.4,0)--(7.4,1.0);\n'
        '\\node at (1.15,0.5) {Sách: $\\dfrac{1}{%s}$};\n'
        '\\node at (3.7,0.5) {Từ thiện: $\\dfrac{1}{%s}$};\n'
        '\\node at (6.25,0.5) {Lớp: $\\dfrac{1}{%s}$};\n'
        '\\node at (8.5,0.5) {Dự phòng};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (b1, b2, b3)
    )

    kq_str = str(R)

    noidungcauhoi = ('''Quỹ lớp $6A$ có tổng cộng $%s$ nghìn đồng. Ban cán sự lớp dùng $\\dfrac{1}{%s}$ quỹ để mua sách tham khảo, $\\dfrac{1}{%s}$ quỹ để ủng hộ từ thiện và $\\dfrac{1}{%s}$ quỹ để trang trí lớp học; phần còn lại giữ làm quỹ dự phòng (như sơ đồ minh họa).\\\\
%s
Số tiền giữ lại làm quỹ dự phòng bằng bao nhiêu nghìn đồng?''' % (T, b1, b2, b3, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Tổng phần quỹ đã chi cho ba hoạt động là:\\\\
$\\dfrac{1}{%s} + \\dfrac{1}{%s} + \\dfrac{1}{%s} = \\dfrac{%s}{%s}$ (tổng quỹ).\\\\
Phân số biểu thị phần quỹ dự phòng còn lại là:\\\\
$1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (tổng quỹ).\\\\
Số tiền quỹ dự phòng là: $\\dfrac{%s}{%s} \\cdot %s = %s$ (nghìn đồng).\\\\
Vậy đáp án là $%s$.''' % (
        b1, b2, b3, f_used.numerator, f_used.denominator,
        f_used.numerator, f_used.denominator, f_rem.numerator, f_rem.denominator,
        f_rem.numerator, f_rem.denominator, T, kq_str, kq_str
    ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
