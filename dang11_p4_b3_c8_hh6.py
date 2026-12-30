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
def bt_dang11_p4_b3_c8_hh6(self):
    a = random.choice([4, 5, 6])
    b = random.choice([5, 7, 8])
    c = a + b
    m = random.choice([4, 5, 6])
    n = random.choice([6, 7, 8])
    p = m + n - random.choice([2, 3])
    noidungcauhoi = (
        'Xét hai bộ ba điểm sau:\n'
        '\\begin{itemize}\n'
        '\\item Ba điểm $A, B, C$ có $AB = %d\\text{ cm}$, $BC = %d\\text{ cm}$, $AC = %d\\text{ cm}$.\n'
        '\\item Ba điểm $M, N, P$ có $MN = %d\\text{ cm}$, $NP = %d\\text{ cm}$, $MP = %d\\text{ cm}$.\n'
        '\\end{itemize}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong ba điểm $A, B, C$, điểm nào nằm giữa hai điểm còn lại? Giải thích và kết luận về sự thẳng hàng của $A, B, C$.\n'
        '\\item Ba điểm $M, N, P$ có thẳng hàng không? Giải thích chặt chẽ bằng cách kiểm tra cả ba trường hợp điểm nằm giữa.\n'
        '\\end{enumEX}'
    ) % (a, b, c, m, n, p)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ta thấy: $AB + BC = %d + %d = %d = AC$.\\\\\n'
        'Vì tổng độ dài hai đoạn $AB$ và $BC$ bằng độ dài đoạn $AC$ nên điểm $B$ nằm giữa hai điểm $A$ và $C$.\\\\\n'
        'Do có điểm $B$ nằm giữa $A$ và $C$ nên ba điểm $A, B, C$ thẳng hàng.\n'
        '\\item Kiểm tra từng khả năng nằm giữa của ba điểm $M, N, P$:\n'
        '\\begin{itemize}\n'
        '\\item Nếu $M$ nằm giữa $N$ và $P$ thì phải có $MN + MP = NP$, nhưng $%d + %d = %d \\ne %d$.\n'
        '\\item Nếu $N$ nằm giữa $M$ và $P$ thì phải có $MN + NP = MP$, nhưng $%d + %d = %d \\ne %d$.\n'
        '\\item Nếu $P$ nằm giữa $M$ và $N$ thì phải có $MP + PN = MN$, nhưng $%d + %d = %d \\ne %d$.\n'
        '\\end{itemize}\n'
        'Vì không có điểm nào nằm giữa hai điểm còn lại nên ba điểm $M, N, P$ không thẳng hàng.\n'
        '\\end{enumEX}'
    ) % (a, b, c, m, p, m + p, n, m, n, m + n, p, p, n, p + n, m)
    return _p4_wrap(noidungcauhoi, loigiai)
