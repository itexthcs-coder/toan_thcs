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

def bt_dang14_p3_b1_c6_ds6(self):
    # Dạng 14: Lập phân số có giá trị nguyên hoặc tối giản từ tập các số nguyên cho trước
    # Cho 5 so nguyen khac 0 (bao gom am va duong), lap phan so a/b voi a != b lay tu tap do.
    # Dem so phan so toi gian HOAC so phan so co gia tri la so nguyen.
    pool_opts = [
        [-6, -3, 2, 4, 9],
        [-8, -4, 3, 5, 6],
        [-10, -5, 2, 3, 6],
        [-9, -3, 2, 4, 8],
        [-12, -4, 3, 5, 7],
        [-6, -2, 3, 5, 8]
    ]
    nums = random.choice(pool_opts)[:]
    random.shuffle(nums)
    mode = random.choice(['integer_val', 'irreducible'])

    pairs = []
    for a in nums:
        for b in nums:
            if a != b:
                if mode == 'integer_val' and a % b == 0:
                    pairs.append((a, b))
                elif mode == 'irreducible' and math.gcd(abs(a), abs(b)) == 1:
                    pairs.append((a, b))

    ans = len(pairs)
    kq_str = str(ans)
    nums_str = ', '.join(str(v) for v in nums)
    pairs_str = ';\\; '.join(['\\dfrac{%s}{%s}' % (x[0], x[1]) for x in pairs])

    if mode == 'integer_val':
        noidungcauhoi = ('Từ tập hợp gồm $5$ số nguyên $\\{%s\\}$, lập tất cả các phân số $\\dfrac{a}{b}$ với $a, b$ là hai số khác nhau lấy từ tập trên. Có bao nhiêu phân số lập được có giá trị là một số nguyên?' % (nums_str))
        loigiai = ('Phân số $\\dfrac{a}{b}$ ($a \\neq b$) có giá trị nguyên khi $a$ chia hết cho $b$.\\\\Các phân số thỏa mãn điều kiện là: $%s$.\\\\Vậy có tất cả $%s$ phân số có giá trị là số nguyên.' % (pairs_str, kq_str))
    else:
        noidungcauhoi = ('Từ tập hợp gồm $5$ số nguyên $\\{%s\\}$, lập tất cả các phân số $\\dfrac{a}{b}$ với $a, b$ là hai số khác nhau lấy từ tập trên. Có bao nhiêu phân số tối giản lập được?' % (nums_str))
        loigiai = ('Phân số $\\dfrac{a}{b}$ ($a \\neq b$) là phân số tối giản khi $a$ và $b$ chỉ có ước chung là $1$ và $-1$.\\\\Liệt kê các phân số thỏa mãn là: $%s$.\\\\Vậy có tất cả $%s$ phân số tối giản lập được.' % (pairs_str, kq_str))

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
