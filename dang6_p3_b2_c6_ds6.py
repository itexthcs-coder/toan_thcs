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


def bt_dang6_p3_b2_c6_ds6(self):
    # Dạng 6: Tìm tổng tất cả các số tự nhiên n khác 0 để phân số A/n viết thành hỗn số dương có phần nguyên bằng q
    while True:
        q = random.randint(2, 6)
        n_low = random.randint(3, 8)
        n_high = n_low + random.randint(1, 3)
        lo = q * n_high + 1
        hi = (q + 1) * n_low - 1
        if lo <= hi:
            A = random.randint(lo, hi)
            valid_n = [n for n in range(1, A + 1) if q * n < A < (q + 1) * n]
            if 2 <= len(valid_n) <= 4 and sum(valid_n) <= 99:
                break

    S = sum(valid_n)
    kq_str = str(S)
    n_list_str = '; '.join([str(n) for n in valid_n])
    sum_str = ' + '.join([str(n) for n in valid_n])
    ex_n = valid_n[0]
    ex_r = A - q * ex_n

    noidungcauhoi = ('''Cho phân số $P = \\dfrac{%s}{n}$ với $n \\in \\mathbb{N}^*$. Tính tổng tất cả các giá trị tự nhiên của $n$ để phân số $P$ viết được dưới dạng hỗn số dương có phần nguyên bằng $%s$.''' % (A, q))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Để phân số $\\dfrac{%s}{n}$ viết được dưới dạng hỗn số dương có phần nguyên bằng $%s$ (và phần phân số khác $0$, nhỏ hơn $1$), khi chia $%s$ cho $n$ phải được thương bằng $%s$ và số dư $r$ thỏa mãn $0 < r < n$.\\\\
Điều này tương đương với $%s \\cdot n < %s < %s \\cdot n$.\\\\
Kiểm tra các giá trị tự nhiên $n$ thỏa mãn điều kiện trên (chú ý loại trường hợp chia hết nếu có), ta tìm được $n \\in \\{%s\\}$ (ví dụ với $n = %s$ thì $\\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$).\\\\
Tổng các giá trị của $n$ là: $%s = %s$.\\\\
Vậy đáp án là $%s$.'''
               % (A, q, A, q, q, A, q + 1,
                  n_list_str, ex_n, A, ex_n, q, ex_r, ex_n,
                  sum_str, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
