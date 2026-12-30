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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang2_p3_b5_c9_ds6(self):
    p, q = random.choice([(2, 3), (3, 4), (3, 5), (4, 5), (2, 5), (3, 7)])
    while True:
        L = random.randint(10, 28)
        R = L + random.randint(32, 58)
        div_p = [n for n in range(L, R + 1) if n % p == 0]
        div_q = [n for n in range(L, R + 1) if n % q == 0]
        both = [n for n in range(L, R + 1) if n % p == 0 and n % q == 0]
        ans = len(div_p) + len(div_q) - 2 * len(both)
        if len(both) >= 1 and 1 <= ans <= 9999:
            break
    lcm_pq = math.lcm(p, q)
    noidungcauhoi = (
        'Chọn ngẫu nhiên một số tự nhiên $n$ thuộc tập hợp $A = \\{x \\in \\mathbb{N} \\mid %d \\le x \\le %d\\}$. '
        'Có bao nhiêu kết quả thuận lợi cho sự kiện: “$n$ chia hết cho $%d$ hoặc chia hết cho $%d$, nhưng không đồng thời chia hết cho cả hai số đó”?'
    ) % (L, R, p, q)
    loigiai = (
        'Trong tập $A$ có:\\\\\n'
        '- Số lượng các số chia hết cho $%d$ là $%d$ số ($%d; \\dots; %d$).\\\\\n'
        '- Số lượng các số chia hết cho $%d$ là $%d$ số ($%d; \\dots; %d$).\\\\\n'
        '- Các số đồng thời chia hết cho $%d$ và $%d$ (tức chia hết cho $\\text{BCNN}(%d, %d) = %d$) gồm %s, có $%d$ số.\\\\\n'
        'Số kết quả thỏa mãn điều kiện chia hết cho đúng một trong hai số là:\\\\\n'
        '$%d + %d - 2 \\cdot %d = %d$.'
    ) % (
        p, len(div_p), div_p[0], div_p[-1],
        q, len(div_q), div_q[0], div_q[-1],
        p, q, p, q, lcm_pq, '; '.join(str(x) for x in both), len(both),
        len(div_p), len(div_q), len(both), ans
    )
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
