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


def bt_dang8_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 5)
    pA, pB, pM, pN, pC = pts
    ab = random.choice([5, 6, 7, 8, 9])
    bc = random.choice([4, 6, 8])
    ac = ab + bc
    mc = Decimal(str(ac)) / Decimal('2')
    nc = Decimal(str(bc)) / Decimal('2')
    mn = Decimal(str(ab)) / Decimal('2')
    an = Decimal(str(ab)) + nc
    s_mc = _fmt_dec(mc)
    s_nc = _fmt_dec(nc)
    s_mn = _fmt_dec(mn)
    s_an = _fmt_dec(an)
    noidungcauhoi = (
        'Cho đoạn thẳng $%s%s = %d\\text{ cm}$. Trên tia đối của tia $%s%s$ lấy điểm $%s$ sao cho $%s%s = %d\\text{ cm}$. Gọi $%s$ và $%s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng tỏ rằng điểm $%s$ luôn nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\item Tính độ dài các đoạn thẳng $%s%s$, $%s%s$, $%s%s$ và $%s%s$. Từ đó rút ra nhận xét về tỉ số giữa $%s%s$ và $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, ab, pB, pA, pC, pB, pC, bc, pM, pN, pA, pC, pB, pC, pN, pM, pC, pA, pC, pM, pC, pN, pC, pM, pN, pM, pN, pA, pB)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s$ nằm trên tia đối của tia $%s%s$ nên $%s$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %s%s + %s%s > %s%s$.\\\n'
        'Do đó $%s%s = \\dfrac{%s%s}{2} > \\dfrac{%s%s}{2} = %s%s$.\\\n'
        'Trên tia $%s%s$, vì $%s%s < %s%s$ nên điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\item Ta có $%s%s = %d + %d = %d\\text{ (cm)}$.\\\n'
        'Suy ra $%s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$ và $%s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$.\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.\\\n'
        'Nhận xét: $%s%s = \\dfrac{%s%s}{2}$ (không phụ thuộc vào độ dài $%s%s$).\n'
        '\\end{enumEX}'
    ) % (pC, pB, pA, pB, pA, pC, pA, pC, pA, pB, pB, pC, pB, pC, pM, pC, pA, pC, pB, pC, pN, pC, pC, pA, pC, pN, pC, pM, pN, pC, pM, pA, pC, ab, bc, ac, pM, pC, ac, s_mc, pN, pC, bc, s_nc, pN, pC, pM, pM, pN, pM, pC, pN, pC, s_mc, s_nc, s_mn, pM, pN, pA, pB, pB, pC)
    return _p4_wrap(noidungcauhoi, loigiai)
