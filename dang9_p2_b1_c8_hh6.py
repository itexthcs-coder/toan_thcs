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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang9_p2_b1_c8_hh6(self):
    d = random.choice(['d', 'm', 'a', 'b'])
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P', 'I', 'K'], 4)
    pA, pB, pC, pM = pts[0], pts[1], pts[2], pts[3]
    noidungcauhoi = ('Cho đường thẳng $%s$ và hai điểm phân biệt $%s, %s$ không thuộc đường thẳng $%s$. Xét bài toán tìm điểm $%s$ thuộc đường thẳng $%s$ sao cho ba điểm $%s, %s, %s$ thẳng hàng.' % (d, pA, pB, d, pC, d, pA, pB, pC))
    pair1 = (
        ('\\True Nếu đường thẳng $%s%s$ song song với đường thẳng $%s$ thì không tìm được điểm $%s$ thỏa mãn bài toán' % (pA, pB, d, pC),
         'Đúng. Để $%s, %s, %s$ thẳng hàng thì $%s$ phải thuộc đường thẳng $%s%s$, đồng thời $%s \\in %s$. Nếu $%s%s // %s$ thì $%s%s$ và $%s$ không có điểm chung nào nên không có điểm $%s$.' % (pA, pB, pC, pC, pA, pB, pC, d, pA, pB, d, pA, pB, d, pC)),
        ('Dù vị trí của $%s$ và $%s$ như thế nào, ta luôn tìm được ít nhất một điểm $%s \\in %s$ để $%s, %s, %s$ thẳng hàng' % (pA, pB, pC, d, pA, pB, pC),
         'Sai. Khi đường thẳng $%s%s$ song song với $%s$ thì không tồn tại điểm chung $%s$ nào giữa chúng.' % (pA, pB, d, pC)),
    )
    pair2 = (
        ('\\True Nếu đường thẳng $%s%s$ cắt đường thẳng $%s$ tại điểm $%s$ thì có duy nhất một điểm $%s$ thỏa mãn (chính là $%s$)' % (pA, pB, d, pM, pC, pM),
         'Đúng. Điểm $%s$ cần tìm phải là điểm chung của $%s%s$ và $%s$. Vì hai đường thẳng cắt nhau chỉ có đúng $1$ giao điểm $%s$ nên $%s$ trùng $%s$.' % (pC, pA, pB, d, pM, pC, pM)),
        ('Nếu đường thẳng $%s%s$ cắt đường thẳng $%s$ tại $%s$ thì có vô số điểm $%s \\in %s$ để $%s, %s, %s$ thẳng hàng' % (pA, pB, d, pM, pC, d, pA, pB, pC),
         'Sai. Hai đường thẳng phân biệt $%s%s$ và $%s$ chỉ cắt nhau tại $1$ điểm duy nhất là $%s$, nên chỉ có duy nhất $1$ điểm $%s$ thỏa mãn.' % (pA, pB, d, pM, pC)),
    )
    pair3 = (
        ('\\True Nếu tồn tại điểm $%s \\in %s$ sao cho $%s, %s, %s$ thẳng hàng thì $%s$ chính là giao điểm của $%s%s$ và $%s$' % (pC, d, pA, pB, pC, pC, pA, pB, d),
         'Đúng. Vì $%s, %s, %s$ thẳng hàng nên $%s$ thuộc đường thẳng $%s%s$. Lại có $%s \\in %s$, mà $%s%s$ khác $%s$ (do $%s \\notin %s$), nên $%s$ là giao điểm của $%s%s$ và $%s$.' % (pA, pB, pC, pC, pA, pB, pC, d, pA, pB, d, pA, d, pC, pA, pB, d)),
        ('Nếu tồn tại điểm $%s \\in %s$ sao cho $%s, %s, %s$ thẳng hàng thì đường thẳng $%s%s$ trùng với đường thẳng $%s$' % (pC, d, pA, pB, pC, pA, pB, d),
         'Sai. Theo giả thiết $%s \\notin %s$ và $%s \\notin %s$ nên đường thẳng $%s%s$ không thể trùng với đường thẳng $%s$.' % (pA, d, pB, d, pA, pB, d)),
    )
    pair4 = (
        ('\\True Không thể tìm được hai điểm phân biệt trên $%s$ cùng thẳng hàng với hai điểm $%s, %s$' % (d, pA, pB),
         'Đúng. Nếu có hai điểm phân biệt trên $%s$ cùng thuộc đường thẳng $%s%s$ thì đường thẳng $%s$ sẽ trùng với $%s%s$, vô lí vì $%s \\notin %s$.' % (d, pA, pB, d, pA, pB, pA, d)),
        ('Có thể tìm được đúng hai điểm phân biệt $%s_1, %s_2 \\in %s$ để cả $%s, %s, %s_1$ và $%s, %s, %s_2$ đều thẳng hàng' % (pC, pC, d, pA, pB, pC, pA, pB, pC),
         'Sai. Đường thẳng $%s%s$ và đường thẳng $%s$ phân biệt nên không thể có $2$ điểm chung.' % (pA, pB, d)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
