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
def bt_dang7_p4_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q'], 3)
    pA, pB, pM = pts
    oa = random.choice([3, 4, 5])
    ab = random.choice([5, 6, 7, 8])
    ob = oa + ab
    ex_m = random.choice([2, 3])
    noidungcauhoi = (
        'Trên tia $Ox$ lấy hai điểm cố định $%s$ và $%s$ sao cho $O%s = %d\\text{ cm}$ và $O%s = %d\\text{ cm}$. '
        'Gọi $%s$ là một điểm bất kì nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh rằng điểm $%s$ luôn nằm giữa hai điểm $O$ và $%s$, đồng thời tính độ dài đoạn thẳng $%s%s$.\n'
        '\\item Chứng minh rằng dù điểm $%s$ thay đổi vị trí giữa $%s$ và $%s$, giá trị của các biểu thức $%s%s + %s%s$ và $O%s - %s%s$ luôn không đổi. Hãy tính các giá trị không đổi đó (kể cả khi $%s%s = %d\\text{ cm}$).\n'
        '\\end{enumEX}'
    ) % (pA, pB, pA, oa, pB, ob, pM, pA, pB, pA, pM, pA, pB, pM, pA, pB, pA, pM, pM, pB, pM, pA, pM, pA, pM, ex_m)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trên tia $Ox$, vì $O%s < O%s$ ($%d < %d$) nên điểm $%s$ nằm giữa $O$ và $%s$. Suy ra $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.\\\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ (nên $%s$ nằm cùng phía với $%s$ đối với $%s$, tức thuộc tia $%sx$ hướng ra xa $O$), suy ra điểm $%s$ nằm giữa $O$ và $%s$.\n'
        '\\item Ta xét hai biểu thức:\\\\\n'
        '- Vì điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ nên: $%s%s + %s%s = %s%s = %d\\text{ cm}$ (không đổi, không phụ thuộc vị trí $%s$).\\\\\n'
        '- Vì điểm $%s$ nằm giữa $O$ và $%s$ nên $O%s + %s%s = O%s \\Rightarrow O%s - %s%s = O%s = %d\\text{ cm}$ (luôn không đổi, kể cả khi $%s%s = %d\\text{ cm}$ thì $O%s = %d + %d = %d\\text{ cm}$ và $%d - %d = %d\\text{ cm}$).\n'
        '\\end{enumEX}'
    ) % (pA, pB, oa, ob, pA, pB, pA, pB, pB, pA, ob, oa, ab, pM, pA, pB, pM, pB, pA, pA, pA, pM, pM, pA, pB, pA, pM, pM, pB, pA, pB, ab, pM, pA, pM, pA, pA, pM, pM, pM, pA, pM, pA, oa, pA, pM, ex_m, pM, oa, ex_m, oa + ex_m, oa + ex_m, ex_m, oa)
    return _p4_wrap(noidungcauhoi, loigiai)
