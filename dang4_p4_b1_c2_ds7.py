# -*- coding: utf-8 -*-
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
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def fmt_vn(val):
    return str(val).replace('.', ',')

def fmt_int_vn(n):
    return f"{int(n):,}".replace(',', '.')

def bt_dang4_p4_b1_c2_ds7(self):
    # Dạng 4: Tìm x trong đẳng thức chứa số thập phân vô hạn tuần hoàn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ck1 = random.choice([18, 27, 36, 45, 54, 63, 72])
        int2 = randint(1, 3)
        d2 = randint(1, 7)
        ck2 = random.choice([3, 6])
        int3 = randint(3, 6)
        ck3 = random.choice([1, 2, 4, 5, 7, 8])
        
        f1 = Rational(ck1, 99)
        f2 = int2 + Rational(d2 * 9 + ck2, 90)
        f3 = int3 + Rational(ck3, 9)
        
        ve_phai = f3 - f2
        x_val = ve_phai / f1
        
        s1 = '0,(%s)' % ck1
        s2 = '%s,%s(%s)' % (int2, d2, ck2)
        s3 = '%s,(%s)' % (int3, ck3)
        
        noidungcauhoi = ("""Tìm số hữu tỉ $x$, biết:\\\\*
$$%s \\cdot x + %s = %s$$""" % (s1, s2, s3))
        
        loigiai = ("""Đổi các số thập phân vô hạn tuần hoàn sang phân số tối giản:\\\\*
$%s = \\dfrac{%s}{99} = %s$;\\\\*
$%s = %s + \\dfrac{%s}{90} = %s$;\\\\*
$%s = %s + \\dfrac{%s}{9} = %s$.\\\\*
Phương trình đã cho trở thành:\\\\*
$%s \\cdot x + %s = %s$\\\\*
$%s \\cdot x = %s - %s$\\\\*
$%s \\cdot x = %s$\\\\*
$x = %s : %s = %s$.\\\\*
Vậy $x = %s$.""" % (
            s1, ck1, latex(f1),
            s2, int2, d2 * 9 + ck2, latex(f2),
            s3, int3, ck3, latex(f3),
            latex(f1), latex(f2), latex(f3),
            latex(f1), latex(f3), latex(f2),
            latex(f1), latex(ve_phai),
            latex(ve_phai), latex(f1), latex(x_val),
            latex(x_val)
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
