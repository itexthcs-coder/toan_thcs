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

def bt_dang5_p2_b2_c8_hh6(self):
    pA, pB, pM = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 3)
    noidungcauhoi = ('Cho hai điểm phân biệt $%s$ và $%s$. Gọi $\\mathcal{H}$ là hình gồm điểm $%s$ và tất cả các điểm nằm khác phía với điểm $%s$ đối với điểm $%s$ (cùng trên đường thẳng $%s%s$).' % (pA, pB, pA, pB, pA, pA, pB))
    pair1 = (
        ('\\True Hình $\\mathcal{H}$ là một tia có gốc là điểm $%s$' % pA,
         'Đúng. Điểm $%s$ chia đường thẳng $%s%s$ thành hai phần; hình gồm $%s$ và phần đường thẳng nằm khác phía với $%s$ đối với $%s$ chính là một tia gốc $%s$.' % (pA, pA, pB, pA, pB, pA, pA)),
        ('Hình $\\mathcal{H}$ không phải là một tia mà là một đường thẳng' % (),
         'Sai. Hình $\\mathcal{H}$ chỉ gồm điểm $%s$ và một phần đường thẳng $%s%s$ bị chia ra bởi $%s$, nên $\\mathcal{H}$ là một tia gốc $%s$.' % (pA, pA, pB, pA, pA)),
    )
    pair2 = (
        ('\\True Hình $\\mathcal{H}$ chính là tia đối của tia $%s%s$' % (pA, pB),
         'Đúng. Tia $%s%s$ gồm điểm $%s$ và các điểm cùng phía với $%s$ đối với $%s$; do đó hình $\\mathcal{H}$ và tia $%s%s$ chung gốc $%s$ và hợp thành đường thẳng $%s%s$, tức $\\mathcal{H}$ là tia đối của tia $%s%s$.' % (pA, pB, pA, pB, pA, pA, pB, pA, pA, pB, pA, pB)),
        ('Hình $\\mathcal{H}$ và tia $%s%s$ trùng nhau' % (pA, pB),
         'Sai. Tia $%s%s$ chứa điểm $%s$, còn hình $\\mathcal{H}$ gồm các điểm khác phía với $%s$ đối với $%s$, nên chúng là hai tia đối nhau.' % (pA, pB, pB, pB, pA)),
    )
    pair3 = (
        ('\\True Nếu điểm $%s$ thuộc hình $\\mathcal{H}$ và $%s \\ne %s$ thì điểm $%s$ nằm giữa $%s$ và $%s$' % (pM, pM, pA, pA, pM, pB),
         'Đúng. Vì $%s$ và $%s$ nằm khác phía đối với $%s$ trên đường thẳng $%s%s$ nên điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.' % (pM, pB, pA, pA, pB, pA, pM, pB)),
        ('Điểm $%s$ nằm thuộc hình $\\mathcal{H}$' % pB,
         'Sai. Điểm $%s$ không nằm khác phía với chính nó đối với điểm $%s$, nên $%s$ không thuộc hình $\\mathcal{H}$.' % (pB, pA, pB)),
    )
    pair4 = (
        ('\\True Hai tia $\\mathcal{H}$ và tia $%s%s$ có đúng $1$ điểm chung duy nhất là điểm $%s$' % (pA, pB, pA),
         'Đúng. Hai tia đối nhau chỉ có duy nhất $1$ điểm chung là gốc chung của chúng, tức là điểm $%s$.' % pA),
        ('Hình $\\mathcal{H}$ và tia $%s%s$ không có điểm chung nào' % (pA, pB),
         'Sai. Cả hình $\\mathcal{H}$ và tia $%s%s$ đều chứa gốc $%s$ nên chúng có đúng $1$ điểm chung là $%s$.' % (pA, pB, pA, pA)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
