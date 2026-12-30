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


def bt_dang11_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q'], 5)
    pA, pP, pM, pQ, pB = pts
    x_len = random.choice([2, 3, 4, 5])
    aq = 3 * x_len
    ab = 4 * x_len
    pq = 2 * x_len
    noidungcauhoi = (
        'Cho đoạn thẳng $%s%s$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$; $%s$ và $%s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng tỏ rằng điểm $%s$ là trung điểm của đoạn thẳng $%s%s$.\n'
        '\\item Biết $%s%s = %d\\text{ cm}$, hãy tính độ dài các đoạn thẳng $%s%s$ và $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pM, pA, pB, pP, pQ, pA, pM, pM, pB, pM, pP, pQ, pA, pQ, aq, pA, pB, pP, pQ)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s$ nằm giữa $%s, %s$ và $%s$ thuộc $%s%s$, $%s$ thuộc $%s%s$ nên $%s$ nằm giữa hai điểm $%s$ và $%s$.\\\n'
        'Vì $%s$ là trung điểm $%s%s$ nên $%s%s = %s%s = \\dfrac{%s%s}{2}$; vì $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%s%s}{2}$, và $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%s%s}{2}$.\\\n'
        'Suy ra $%s%s = %s%s$, do đó $%s$ là trung điểm của đoạn thẳng $%s%s$.\n'
        '\\item Nếu coi mỗi đoạn $%s%s = %s%s = %s%s = %s%s$ bằng $1$ phần thì $%s%s = 3$ phần và $%s%s = 4$ phần.\\\n'
        'Giá trị $1$ phần là: $\\dfrac{%d}{3} = %d\\text{ (cm)}$.\\\n'
        'Vậy $%s%s = 4 \\cdot %d = %d\\text{ (cm)}$ và $%s%s = 2 \\cdot %d = %d\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (pM, pA, pB, pP, pA, pM, pQ, pM, pB, pM, pP, pQ, pM, pA, pB, pA, pM, pM, pB, pA, pB, pP, pA, pM, pP, pM, pA, pM, pQ, pM, pB, pM, pQ, pM, pB, pP, pM, pM, pQ, pM, pP, pQ, pA, pP, pP, pM, pM, pQ, pQ, pB, pA, pQ, pA, pB, aq, x_len, pA, pB, x_len, ab, pP, pQ, x_len, pq)
    return _p4_wrap(noidungcauhoi, loigiai)
