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
def bt_dang6_p3_b2_c8_hh6(self):
    k = random.choice([3, 4, 5, 6, 7])
    a = random.choice([3, 4, 5, 6])
    b = random.choice([2, 3, 4, 5])
    ca = int(sp.binomial(a, 2))
    cb = int(sp.binomial(b, 2))
    per_line = ca + cb
    ans = k * per_line
    kq_str = str(ans)
    noidungcauhoi = (
        'Cho $%d$ đường thẳng phân biệt cùng đi qua điểm $O$. Trên mỗi đường thẳng đó, người ta lấy $%d$ điểm nằm về một phía đối với điểm $O$ và $%d$ điểm nằm về phía đối diện đối với điểm $O$ (tất cả đều khác $O$). '
        'Hỏi trong các điểm vừa lấy trên cả $%d$ đường thẳng, có tất cả bao nhiêu cặp hai điểm phân biệt nằm cùng phía đối với điểm $O$?'
    ) % (k, a, b, k)
    loigiai = (
        'Hai điểm nằm cùng phía đối với điểm $O$ phải cùng thuộc một đường thẳng đi qua $O$ (cùng nằm trên một tia gốc $O$).\\\\\n'
        'Trên mỗi đường thẳng đi qua $O$:\\\\\n'
        '- Số cặp hai điểm nằm cùng về phía thứ nhất đối với $O$ là: $\\dfrac{%d \\cdot %d}{2} = %d$ (cặp).\\\\\n'
        '- Số cặp hai điểm nằm cùng về phía đối diện đối với $O$ là: $\\dfrac{%d \\cdot %d}{2} = %d$ (cặp).\\\\\n'
        'Vậy trên mỗi đường thẳng có $%d + %d = %d$ (cặp).\\\\\n'
        'Trên cả $%d$ đường thẳng phân biệt đi qua $O$, tổng số cặp hai điểm nằm cùng phía đối với $O$ là: $%d \\cdot %d = %d$ (cặp).'
    ) % (a, a - 1, ca, b, b - 1, cb, ca, cb, per_line, k, k, per_line, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
