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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang10_p4_b4_c8_hh6(self):
    pts = random.sample(['P', 'Q', 'A', 'B', 'C'], 5)
    pP, pC, pB, pA, pQ = pts
    x_len = random.choice([2, 3, 4])
    pq = 8 * x_len
    pe1 = 4 * x_len
    pe2 = 2 * x_len
    pe3 = x_len
    e1e3 = 3 * x_len
    e2q = 6 * x_len
    noidungcauhoi = (
        'Cho đoạn thẳng $%s%s = %d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$, $%s$ là trung điểm của đoạn thẳng $%s%s$ và $%s$ là trung điểm của đoạn thẳng $%s%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài các đoạn thẳng $%s%s$, $%s%s$ và $%s%s$.\n'
        '\\item Tính độ dài các đoạn thẳng $%s%s$ và $%s%s$, đồng thời chứng tỏ $%s%s = \\dfrac{1}{8}%s%s$.\n'
        '\\end{enumEX}'
    ) % (pP, pQ, pq, pA, pP, pQ, pB, pP, pA, pC, pP, pB, pP, pA, pP, pB, pP, pC, pA, pC, pB, pQ, pP, pC, pP, pQ)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\n'
        'Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\n'
        'Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\n'
        '\\item Trên tia $%s%s$, vì $%s%s < %s%s < %s%s$ nên $%s$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$.\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$.\\\n'
        'Ta có $%s%s = \\dfrac{1}{2}%s%s = \\dfrac{1}{2}\\left(\\dfrac{1}{2}%s%s\\right) = \\dfrac{1}{4}\\left(\\dfrac{1}{2}%s%s\\right) = \\dfrac{1}{8}%s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pP, pQ, pP, pA, pP, pQ, pq, pe1, pB, pP, pA, pP, pB, pP, pA, pe1, pe2, pC, pP, pB, pP, pC, pP, pB, pe2, pe3, pP, pQ, pP, pC, pP, pB, pP, pA, pC, pP, pA, pA, pC, pP, pA, pP, pC, pe1, pe3, e1e3, pB, pP, pQ, pB, pQ, pP, pQ, pP, pB, pq, pe2, e2q, pP, pC, pP, pB, pP, pA, pP, pQ, pP, pQ)
    return _p4_wrap(noidungcauhoi, loigiai)
