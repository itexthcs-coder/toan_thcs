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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang2_p3_b2_c8_hh6(self):
    b = random.choice([2, 3, 4, 5, 6, 7])
    d = random.choice([1, 2, 3, 4, 5])
    a = b + d
    p_val = a * b
    total_pts = a + b + 1
    ans = 2 * total_pts
    kq_str = str(ans)
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy điểm $O$. Trên tia $Ox$ lấy $a$ điểm phân biệt khác $O$, trên tia $Oy$ lấy $b$ điểm phân biệt khác $O$. '
        'Biết rằng số điểm lấy trên tia $Ox$ nhiều hơn số điểm lấy trên tia $Oy$ là $%d$ điểm và có tất cả $%d$ cặp hai điểm (trong $a + b$ điểm mới lấy) nằm khác phía đối với điểm $O$. '
        'Hỏi có tất cả bao nhiêu tia phân biệt nằm trên đường thẳng $xy$ mà gốc của mỗi tia là một trong các điểm đã đánh dấu (kể cả điểm $O$)?'
    ) % (d, p_val)
    loigiai = (
        'Mỗi cặp điểm nằm khác phía đối với điểm $O$ gồm $1$ điểm trên tia $Ox$ và $1$ điểm trên tia $Oy$, nên số cặp là $a \\cdot b = %d$.\\\\\n'
        'Theo đề bài, $a - b = %d$ và $a \\cdot b = %d$ với $a, b$ là các số nguyên dương. Suy ra $a = %d$ và $b = %d$ (vì $%d - %d = %d$ và $%d \\cdot %d = %d$).\\\\\n'
        'Tổng số điểm đã đánh dấu trên đường thẳng $xy$ (kể cả điểm $O$) là: $%d + %d + 1 = %d$ (điểm).\\\\\n'
        'Mỗi điểm trên đường thẳng $xy$ là gốc của hai tia đối nhau trên $xy$, và hai tia có gốc khác nhau thì là hai tia phân biệt.\\\\\n'
        'Vậy tổng số tia phân biệt có được là: $2 \\cdot %d = %d$ (tia).'
    ) % (p_val, d, p_val, a, b, a, b, d, a, b, p_val, a, b, total_pts, total_pts, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
