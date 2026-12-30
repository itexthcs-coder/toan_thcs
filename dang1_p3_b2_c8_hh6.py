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
def bt_dang1_p3_b2_c8_hh6(self):
    n = random.choice([7, 8, 9, 10, 11, 12, 13, 14, 15])
    r = random.randint(2, n - 1)
    left_cnt = r - 1
    right_cnt = n - r
    ans = left_cnt * right_cnt
    kq_str = str(ans)
    noidungcauhoi = (
        'Trên đường thẳng $xy$, lấy $%d$ điểm phân biệt $A_1, A_2, \\dots, A_{%d}$ xếp theo thứ tự từ trái sang phải (từ phía $x$ sang phía $y$). '
        'Hỏi điểm $A_{%d}$ nằm giữa tất cả bao nhiêu cặp hai điểm phân biệt khác nhau trong $%d$ điểm đã cho?'
    ) % (n, n, r, n)
    loigiai = (
        'Trên đường thẳng $xy$ theo thứ tự từ trái sang phải:\\\\\n'
        '- Bên trái điểm $A_{%d}$ (phía tia $A_{%d}x$) có $%d - 1 = %d$ điểm (gồm $A_1, \\dots, A_{%d}$).\\\\\n'
        '- Bên phải điểm $A_{%d}$ (phía tia $A_{%d}y$) có $%d - %d = %d$ điểm (gồm $A_{%d}, \\dots, A_{%d}$).\\\\\n'
        'Điểm $A_{%d}$ nằm giữa hai điểm khi và chỉ khi hai điểm đó nằm khác phía đối với $A_{%d}$, tức là một điểm ở bên trái và một điểm ở bên phải $A_{%d}$.\\\\\n'
        'Vậy số cặp điểm thỏa mãn là: $%d \\cdot %d = %d$ (cặp).'
    ) % (r, r, r, left_cnt, r - 1, r, r, n, r, right_cnt, r + 1, n, r, r, r, left_cnt, right_cnt, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
