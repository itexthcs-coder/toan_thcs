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


def bt_dang10_p3_b2_c6_ds6(self):
    # Dạng 10: So sánh phân số âm qua phân số trung gian -1/2 (hoặc -1), xác định phân số lớn nhất/nhỏ nhất
    mode = random.choice(['half', 'minus1'])
    if mode == 'half':
        b1 = random.choice([11, 13, 15, 17, 19])
        a1 = random.randint(1, (b1 - 1) // 2)
        while math.gcd(a1, b1) != 1:
            a1 = random.randint(1, (b1 - 1) // 2)
        b2 = random.choice([10, 12, 14, 16, 18])
        a2 = b2 // 2
        b3 = random.choice([11, 13, 15, 17, 21])
        a3 = random.randint((b3 + 1) // 2, b3 - 1)
        while math.gcd(a3, b3) != 1:
            a3 = random.randint((b3 + 1) // 2, b3 - 1)
        f_max = (-a1, b1)
        f_min = (-a3, b3)
        reason = ('''Ta so sánh các phân số với phân số trung gian $-\\dfrac{1}{2}$:\\\\
- Vì $2 \\cdot %s = %s < %s$ nên $\\dfrac{%s}{%s} < \\dfrac{1}{2}$, suy ra $\\dfrac{-%s}{%s} > -\\dfrac{1}{2}$.\\\\
- Phân số $\\dfrac{-%s}{%s} = -\\dfrac{1}{2}$.\\\\
- Vì $2 \\cdot %s = %s > %s$ nên $\\dfrac{%s}{%s} > \\dfrac{1}{2}$, suy ra $\\dfrac{-%s}{%s} < -\\dfrac{1}{2}$.\\\\
Suy ra $\\dfrac{-%s}{%s} < \\dfrac{-%s}{%s} < \\dfrac{-%s}{%s}$.\\\\
''' % (a1, 2 * a1, b1, a1, b1, a1, b1,
       a2, b2,
       a3, 2 * a3, b3, a3, b3, a3, b3,
       a3, b3, a2, b2, a1, b1))
    else:
        b1 = random.choice([13, 17, 19, 23, 25])
        a1 = random.randint(b1 - 4, b1 - 1)
        while math.gcd(a1, b1) != 1:
            a1 = random.randint(b1 - 4, b1 - 1)
        b2 = random.choice([11, 14, 16, 18])
        a2 = b2
        b3 = random.choice([13, 15, 19, 21])
        a3 = random.randint(b3 + 1, b3 + 5)
        while math.gcd(a3, b3) != 1:
            a3 = random.randint(b3 + 1, b3 + 5)
        f_max = (-a1, b1)
        f_min = (-a3, b3)
        reason = ('''Ta so sánh các phân số với số trung gian $-1$:\\\\
- Vì $%s < %s$ nên $\\dfrac{-%s}{%s} > -1$.\\\\
- Phân số $\\dfrac{-%s}{%s} = -1$.\\\\
- Vì $%s > %s$ nên $\\dfrac{-%s}{%s} < -1$.\\\\
Suy ra $\\dfrac{-%s}{%s} < \\dfrac{-%s}{%s} < \\dfrac{-%s}{%s}$.\\\\
''' % (a1, b1, a1, b1,
       a2, b2,
       a3, b3, a3, b3,
       a3, b3, a2, b2, a1, b1))

    ask_type = random.choice(['lớn nhất', 'nhỏ nhất'])
    target = f_max if ask_type == 'lớn nhất' else f_min
    ans_val = target[0] + target[1]

    items = [(-a1, b1), (-a2, b2), (-a3, b3)]
    random.shuffle(items)
    items_str = '; '.join(['\\dfrac{%s}{%s}' % (t, m) for t, m in items])
    kq_str = str(ans_val)

    noidungcauhoi = ('''Trong ba phân số $%s$, phân số %s (viết dưới dạng mẫu dương) có tổng của tử số và mẫu số bằng bao nhiêu?''' % (items_str, ask_type))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''%sVậy phân số %s là $\\dfrac{%s}{%s}$.\\\\
Tổng của tử số và mẫu số là: $(%s) + %s = %s$.\\\\
Vậy đáp án là $%s$.'''
               % (reason, ask_type, target[0], target[1], target[0], target[1], kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
