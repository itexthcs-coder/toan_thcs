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

def bt_dang8_p2_b1_c8_hh6(self):
    n = random.choice([4, 5, 6, 7])
    c_n = int(sp.binomial(n, 2))
    c_all = int(sp.binomial(n + 1, 2))
    noidungcauhoi = ('Cho điểm $O$ và $%d$ điểm phân biệt $A_1, A_2, \\ldots, A_%d$ khác $O$, sao cho trong tất cả $%d$ điểm đã cho không có ba điểm nào thẳng hàng.' % (n, n, n + 1))
    pair1 = (
        ('\\True Số đường thẳng đi qua điểm $O$ và một trong $%d$ điểm còn lại là $%d$ đường thẳng' % (n, n),
         'Đúng. Với mỗi điểm $A_i$ ($i = 1, 2, \\ldots, %d$), qua $O$ và $A_i$ vẽ được duy nhất $1$ đường thẳng. Vì không có ba điểm nào thẳng hàng nên $%d$ đường thẳng $OA_1, OA_2, \\ldots, OA_%d$ đôi một phân biệt.' % (n, n, n)),
        ('Số đường thẳng đi qua điểm $O$ và một trong $%d$ điểm còn lại là $%d$ đường thẳng' % (n, n + 1),
         'Sai. Có $%d$ điểm khác $O$ nên nối $O$ với từng điểm đó ta được đúng $%d$ đường thẳng.' % (n, n)),
    )
    pair2 = (
        ('\\True Số đường thẳng nối từng cặp trong $%d$ điểm $A_1, A_2, \\ldots, A_%d$ là $%d$ đường thẳng' % (n, n, c_n),
         'Đúng. Số đường thẳng vẽ được qua từng cặp điểm trong $%d$ điểm không có ba điểm nào thẳng hàng là $\\dfrac{%d \\cdot %d}{2} = %d$.' % (n, n, n - 1, c_n)),
        ('Số đường thẳng nối từng cặp trong $%d$ điểm $A_1, A_2, \\ldots, A_%d$ là $%d$ đường thẳng' % (n, n, n * (n - 1)),
         'Sai. Nếu tính $%d \\cdot %d = %d$ thì mỗi đường thẳng bị đếm lặp $2$ lần; kết quả đúng là $\\dfrac{%d \\cdot %d}{2} = %d$.' % (n, n - 1, n * (n - 1), n, n - 1, c_n)),
    )
    pair3 = (
        ('\\True Tổng số đường thẳng phân biệt đi qua hai điểm trong cả $%d$ điểm đã cho là $%d$' % (n + 1, c_all),
         'Đúng. Tổng số đường thẳng là $%d + %d = %d$ (hoặc $\\dfrac{%d \\cdot %d}{2} = %d$).' % (n, c_n, c_all, n + 1, n, c_all)),
        ('Tổng số đường thẳng phân biệt đi qua hai điểm trong cả $%d$ điểm đã cho là $%d$' % (n + 1, c_all + 2),
         'Sai. Vì có $%d$ điểm không có ba điểm nào thẳng hàng nên tổng số đường thẳng phân biệt là $\\dfrac{%d \\cdot %d}{2} = %d$.' % (n + 1, n + 1, n, c_all)),
    )
    pair4 = (
        ('\\True Hai đường thẳng $OA_1$ và $OA_2$ cắt nhau tại giao điểm duy nhất là $O$' % (),
         'Đúng. Vì $O, A_1, A_2$ không thẳng hàng nên $OA_1$ và $OA_2$ là hai đường thẳng phân biệt cùng đi qua $O$, do đó chúng cắt nhau tại $O$.'),
        ('Hai đường thẳng $OA_1$ và $OA_2$ trùng nhau' % (),
         'Sai. Nếu $OA_1$ và $OA_2$ trùng nhau thì ba điểm $O, A_1, A_2$ thẳng hàng, trái giả thiết.'),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
