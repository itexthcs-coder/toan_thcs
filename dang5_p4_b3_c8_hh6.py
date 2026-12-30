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
def bt_dang5_p4_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'N', 'P', 'Q'], 4)
    pA, pM, pN, pB = pts
    v1 = random.choice([2, 3, 4])
    am = random.choice([8, 9, 10, 11])
    v2 = v1 + am
    v3 = random.choice([1, 2, 3])
    mb = random.choice([9, 11, 12, 14])
    v4 = v3 + mb
    ab = am + mb
    mn = random.choice([3, 4, 5])
    an = am + mn
    nb = mb - mn
    noidungcauhoi = (
        'Cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Người ta dùng thước thẳng đo đoạn $%s%s$ qua hai lần đặt thước: '
        'lần thứ nhất điểm $%s$ trùng vạch $%d\\text{ cm}$ và điểm $%s$ trùng vạch $%d\\text{ cm}$; '
        'lần thứ hai điểm $%s$ trùng vạch $%d\\text{ cm}$ và điểm $%s$ trùng vạch $%d\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài các đoạn thẳng $%s%s$, $%s%s$ và $%s%s$.\n'
        '\\item Lấy điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ sao cho $%s%s = %d\\text{ cm}$. Tính độ dài hai đoạn thẳng $%s%s$ và $%s%s$, từ đó kiểm tra đẳng thức $%s%s + %s%s = %s%s$.\n'
        '\\end{enumEX}'
    ) % (pM, pA, pB, pA, pB, pA, v1, pM, v2, pM, v3, pB, v4, pA, pM, pM, pB, pA, pB, pN, pM, pB, pM, pN, mn, pA, pN, pN, pB, pA, pN, pN, pB, pA, pB)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ta có:\\\\\n'
        '- $%s%s = %d - %d = %d\\text{ (cm)}$.\\\\\n'
        '- $%s%s = %d - %d = %d\\text{ (cm)}$.\\\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.\n'
        '\\item Vì $%s$ nằm giữa $%s, %s$ và $%s$ nằm giữa $%s, %s$, nên các điểm xếp theo thứ tự $%s, %s, %s, %s$:\\\\\n'
        '- $%s$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.\\\\\n'
        '- $%s$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$.\\\\\n'
        'Kiểm tra: $%s%s + %s%s = %d + %d = %d = %s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pM, v2, v1, am, pM, pB, v4, v3, mb, pM, pA, pB, pA, pB, pA, pM, pM, pB, am, mb, ab, pM, pA, pB, pN, pM, pB, pA, pM, pN, pB, pM, pA, pN, pA, pN, pA, pM, pM, pN, am, mn, an, pN, pM, pB, pN, pB, pM, pB, pM, pN, mb, mn, nb, pA, pN, pN, pB, an, nb, ab, pA, pB)
    return _p4_wrap(noidungcauhoi, loigiai)
