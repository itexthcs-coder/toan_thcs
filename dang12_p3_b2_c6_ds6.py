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


def bt_dang12_p3_b2_c6_ds6(self):
    # Dạng 12: Đếm số phân số có mẫu m nằm giữa hai hỗn số dương q1 r1/b1 và q2 r2/b2
    while True:
        m = random.choice([6, 8, 10, 12])
        b1 = random.choice([d for d in [2, 3, 4, 5, 6] if m % d == 0])
        b2 = random.choice([d for d in [2, 3, 4, 5, 6] if m % d == 0])
        r1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        r2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        q1 = random.randint(1, 3)
        q2 = q1 + random.randint(1, 2)
        f1 = Fraction(q1 * b1 + r1, b1)
        f2 = Fraction(q2 * b2 + r2, b2)
        ks = [k for k in range(1, 100) if f1 < Fraction(k, m) < f2]
        if 4 <= len(ks) <= 25:
            break

    n1 = f1.numerator * (m // f1.denominator)
    n2 = f2.numerator * (m // f2.denominator)
    cnt = len(ks)
    kq_str = str(cnt)

    noidungcauhoi = ('''Có bao nhiêu phân số có mẫu bằng $%s$ (tử số là số nguyên) lớn hơn $%s\\dfrac{%s}{%s}$ và nhỏ hơn $%s\\dfrac{%s}{%s}$?''' % (m, q1, r1, b1, q2, r2, b2))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Đổi hai hỗn số sang phân số rồi quy đồng về mẫu chung $%s$:\\\\
$%s\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $%s\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Gọi phân số cần tìm là $\\dfrac{k}{%s}$ ($k \\in \\mathbb{Z}$). Ta có $\\dfrac{%s}{%s} < \\dfrac{k}{%s} < \\dfrac{%s}{%s} \\Rightarrow %s < k < %s$.\\\\
Số các giá trị nguyên của $k$ thỏa mãn là: $(%s) - (%s) + 1 = %s$.\\\\
Vậy có $%s$ phân số thỏa mãn.'''
               % (m,
                  q1, r1, b1, f1.numerator, f1.denominator, n1, m,
                  q2, r2, b2, f2.numerator, f2.denominator, n2, m,
                  m, n1, m, m, n2, m, n1, n2,
                  n2 - 1, n1 + 1, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
