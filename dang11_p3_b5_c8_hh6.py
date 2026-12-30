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


def bt_dang11_p3_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 3)
    pA, pB, pC = pts
    m = random.choice([3, 4, 5, 6])
    a = random.choice([1, 2, 3])
    b = random.choice([2, 3, 4, 5])
    c = random.choice([1, 2, 3])
    ans = m + b
    kq_str = str(ans)
    noidungcauhoi = ('Cho tam giác $%s%s%s$. Lấy $%d$ điểm nằm hoàn toàn bên trong tam giác $%s%s%s$; $%d$ điểm nằm giữa $%s$ và $%s$ trên cạnh $%s%s$; $%d$ điểm nằm giữa $%s$ và $%s$ trên cạnh $%s%s$; và $%d$ điểm nằm giữa $%s$ và $%s$ trên cạnh $%s%s$. Hỏi trong tất cả các điểm vừa lấy (cùng ba đỉnh $%s, %s, %s$), có bao nhiêu điểm là điểm trong của góc $\\widehat{%s%s%s}$?' % (pA, pB, pC, m, pA, pB, pC, a, pA, pB, pA, pB, b, pB, pC, pB, pC, c, pA, pC, pA, pC, pA, pB, pC, pB, pA, pC))
    loigiai = ('Góc $\\widehat{%s%s%s}$ có đỉnh $%s$ và hai cạnh là hai tia $%s%s, %s%s$.\\\\\n- Các đỉnh $%s, %s, %s$, $%d$ điểm trên cạnh $%s%s$ và $%d$ điểm trên cạnh $%s%s$ đều nằm trên cạnh của góc nên không phải điểm trong của $\\widehat{%s%s%s}$.\\\\\n- Cả $%d$ điểm bên trong tam giác $%s%s%s$ và $%d$ điểm nằm giữa $%s, %s$ trên cạnh $%s%s$ đều nằm bên trong phần giới hạn bởi hai tia $%s%s, %s%s$ nên đều là điểm trong của $\\widehat{%s%s%s}$.\\\\\nVậy có tất cả: $%d + %d = %d$ (điểm).' % (pB, pA, pC, pA, pA, pB, pA, pC, pA, pB, pC, a, pA, pB, c, pA, pC, pB, pA, pC, m, pA, pB, pC, b, pB, pC, pB, pC, pA, pB, pA, pC, pB, pA, pC, m, b, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
