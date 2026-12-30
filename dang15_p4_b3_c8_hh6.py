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
def bt_dang15_p4_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N'], 4)
    pA, pB, pC, pD = pts
    ab = random.choice([2, 3, 4])
    bc = random.choice([3, 4, 5])
    cd = random.choice([2, 3, 5])
    ac = ab + bc
    bd = bc + cd
    ad = ab + bc + cd
    noidungcauhoi = (
        'Cho đoạn thẳng $%s%s$ dài $%d\\text{ cm}$. Lấy hai điểm $%s$ và $%s$ đều nằm trên đoạn thẳng $%s%s$ sao cho $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài $%s%s$ và chứng minh rằng điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\item Tính độ dài hai đoạn thẳng $%s%s$ và $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pD, ad, pB, pC, pA, pD, pA, pC, ac, pB, pD, bd, pA, pB, pB, pA, pC, pB, pC, pC, pD)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s$ nằm trên đoạn thẳng $%s%s$ (nếu $%s$ khác $%s, %s$ thì $%s$ nằm giữa $%s$ và $%s$) nên: $%s%s + %s%s = %s%s$.\\\\\n'
        'Suy ra $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$.\\\\\n'
        'Trên tia $%s%s$, cả hai điểm $%s$ và $%s$ cùng thuộc đoạn $%s%s$ nên đều nằm trên tia $%s%s$; ta có $%s%s < %s%s$ ($%d\\text{ cm} < %d\\text{ cm}$), suy ra điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\item Tính $%s%s$ và $%s%s$:\n'
        '\\begin{itemize}\n'
        '\\item Vì điểm $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$.\n'
        '\\item Vì $%s$ thuộc đoạn thẳng $%s%s$ nên $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$.\n'
        '\\end{itemize}\n'
        '\\end{enumEX}'
    ) % (pB, pA, pD, pB, pA, pD, pB, pA, pD, pA, pB, pB, pD, pA, pD, pA, pB, pA, pD, pB, pD, ad, bd, ab, pA, pD, pB, pC, pA, pD, pA, pD, pA, pB, pA, pC, ab, ac, pB, pA, pC, pB, pC, pC, pD, pB, pA, pC, pB, pC, pA, pC, pA, pB, ac, ab, bc, pC, pA, pD, pC, pD, pA, pD, pA, pC, ad, ac, cd)
    return _p4_wrap(noidungcauhoi, loigiai)
