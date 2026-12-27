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


def bt_dang13_p3_b2_c6_ds6(self):
    # Dạng 13: Tìm giá trị nguyên lớn nhất (hoặc nhỏ nhất) của x thỏa mãn x/m < q r/b (hoặc x/m > -q r/b)
    while True:
        b = random.choice([3, 4, 5, 6])
        r = random.choice([i for i in range(1, b) if math.gcd(i, b) == 1])
        q = random.randint(1, 5)
        m = random.choice([x for x in range(4, 12) if x % b != 0 and b % x != 0])
        mc = math.lcm(m, b)
        mode = random.choice(['max', 'min'])
        num_h = q * b + r
        if mode == 'max':
            rhs = num_h * (mc // b)
            coeff = mc // m
            if rhs % coeff == 0:
                x_ans = rhs // coeff - 1
            else:
                x_ans = rhs // coeff
            sym = '<'
            rhs_disp = '%s\\dfrac{%s}{%s}' % (q, r, b)
            rhs_frac_s = '\\dfrac{%s}{%s}' % (num_h, b)
            rhs_mc_s = '\\dfrac{%s}{%s}' % (rhs, mc)
            ineq_res = '%sx < %s' % (coeff, rhs)
            ask_w = 'lớn nhất'
        else:
            rhs = -num_h * (mc // b)
            coeff = mc // m
            x_ans = rhs // coeff + 1
            sym = '>'
            rhs_disp = '-%s\\dfrac{%s}{%s}' % (q, r, b)
            rhs_frac_s = '\\dfrac{%s}{%s}' % (-num_h, b)
            rhs_mc_s = '\\dfrac{%s}{%s}' % (rhs, mc)
            ineq_res = '%sx > %s' % (coeff, rhs)
            ask_w = 'nhỏ nhất'
        if -99 <= x_ans <= 99:
            break

    kq_str = str(x_ans)
    noidungcauhoi = ('''Tìm số nguyên $x$ %s thỏa mãn bất đẳng thức $\\dfrac{x}{%s} %s %s$.''' % (ask_w, m, sym, rhs_disp))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Đổi hỗn số sang phân số: $%s = %s$.\\\\
Quy đồng hai phân số về cùng mẫu chung dương $\\text{BCNN}(%s, %s) = %s$:\\\\
$\\dfrac{%sx}{%s} %s %s \\Rightarrow %s$.\\\\
Thử chọn số nguyên $x$ thỏa mãn, ta tìm được giá trị nguyên %s là $x = %s$ (vì $%s \\cdot (%s) = %s %s %s$).\\\\
Vậy đáp án là $%s$.'''
               % (rhs_disp, rhs_frac_s,
                  m, b, mc,
                  mc // m, mc, sym, rhs_mc_s, ineq_res,
                  ask_w, kq_str,
                  coeff, kq_str, coeff * x_ans, sym, rhs, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
