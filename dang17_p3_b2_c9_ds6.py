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


def bt_dang17_p3_b2_c9_ds6(self):
    c_dong = random.sample(range(16, 24), random.randint(2, 4))
    c_bac = random.sample(range(24, 31), random.randint(2, 4))
    c_vang = random.sample(range(31, 40), random.randint(2, 4))
    scores = c_dong + c_bac + c_vang
    random.shuffle(scores)
    nv, nb, nd = len(c_vang), len(c_bac), len(c_dong)
    wv, wb, wd = random.choice([(5, 3, 1), (4, 2, 1), (10, 6, 3)])
    ans = nv * wv + nb * wb + nd * wd
    kq_str = str(ans)
    sc_txt = '; '.join('$%d$' % s for s in scores)
    noidungcauhoi = 'Trong một kì thi, các thí sinh của một đội tuyển đạt số điểm lần lượt là:\\\\\n%s.\\\\\nBiết quy định xếp huy chương: từ $15$ đến dưới $24$ điểm đạt Huy chương đồng; từ $24$ đến dưới $31$ điểm đạt Huy chương bạc; từ $31$ điểm trở lên đạt Huy chương vàng. Mỗi Huy chương vàng, bạc, đồng mang về cho toàn đội lần lượt $%d, %d$ và $%d$ điểm thưởng. Hãy tính tổng điểm thưởng mà đội tuyển giành được.' % (sc_txt, wv, wb, wd)
    loigiai = 'Phân loại vào bảng thống kê huy chương:\\\\\n- Huy chương vàng (từ $31$ điểm trở lên): $%d$ bạn;\\\\\n- Huy chương bạc (từ $24$ đến dưới $31$ điểm): $%d$ bạn;\\\\\n- Huy chương đồng (từ $15$ đến dưới $24$ điểm): $%d$ bạn.\\\\\nTổng điểm thưởng toàn đội là: $%d \\cdot %d + %d \\cdot %d + %d \\cdot %d = %d$. Vậy đáp án là $%d$.' % (nv, nb, nd, nv, wv, nb, wb, nd, wd, ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
