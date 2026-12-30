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


def bt_dang10_p3_b2_c9_ds6(self):
    primes_set = {2, 3, 5, 7, 11, 13, 17, 19, 23}
    squares_set = {1, 4, 9, 16, 25}
    pool = list(range(2, 26))
    while True:
        raw = random.sample(pool, 12)
        ps = [v for v in raw if v in primes_set]
        sqs = [v for v in raw if v in squares_set]
        div5 = [v for v in raw if v % 5 == 0]
        cnts = [len(ps), len(sqs), len(div5)]
        if min(cnts) >= 2 and cnts.count(min(cnts)) == 1:
            break
    groups = [('Số nguyên tố', ps), ('Số chính phương', sqs), ('Số chia hết cho $5$', div5)]
    min_grp_name, min_list = min(groups, key=lambda t: len(t[1]))
    ans = sum(min_list)
    kq_str = str(ans)
    raw_txt = '; '.join('$%d$' % x for x in raw)
    noidungcauhoi = 'Cho dãy gồm $12$ số tự nhiên:\\\\\n%s.\\\\\nLập bảng thống kê số lượng các số thỏa mãn từng tính chất: ``Số nguyên tố\'\', ``Số chính phương\'\' và ``Số chia hết cho $5$\'\'. Tính tổng tất cả các số thuộc nhóm có số lượng ít nhất trong bảng.' % raw_txt
    loigiai = 'Số lượng các số thỏa mãn từng tính chất:\\\\\n- Số nguyên tố ($%d$ số): $%s$;\\\\\n- Số chính phương ($%d$ số): $%s$;\\\\\n- Số chia hết cho $5$ ($%d$ số): $%s$.\\\\\nNhóm có ít số nhất là ``%s\'\', có tổng các số là: $%s = %d$. Vậy đáp án là $%d$.' % (len(ps), ', '.join(str(x) for x in ps), len(sqs), ', '.join(str(x) for x in sqs), len(div5), ', '.join(str(x) for x in div5), min_grp_name, ' + '.join(str(x) for x in min_list), ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
