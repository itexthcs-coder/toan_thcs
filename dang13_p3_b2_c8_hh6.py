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
def bt_dang13_p3_b2_c8_hh6(self):
    a = random.choice([6, 7, 8, 9, 10])
    b = random.choice([6, 7, 8, 9, 10])
    k = random.randint(1, a - 2)
    m = random.randint(1, b - 2)
    between_oa = a - 1 - k
    between_ob = b - 1 - m
    ans = between_oa + between_ob + 1
    kq_str = str(ans)
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy điểm $O$. Trên tia $Ox$ lấy $%d$ điểm phân biệt khác $O$, trên tia $Oy$ lấy $%d$ điểm phân biệt khác $O$. '
        'Chọn điểm $A$ trong $%d$ điểm trên tia $Ox$ sao cho điểm $A$ nằm giữa $O$ và đúng $%d$ điểm khác. '
        'Chọn điểm $B$ trong $%d$ điểm trên tia $Oy$ sao cho điểm $B$ nằm giữa $O$ và đúng $%d$ điểm khác. '
        'Hỏi giữa hai điểm $A$ và $B$ có tất cả bao nhiêu điểm đã đánh dấu (tính cả điểm $O$)?'
    ) % (a, b, a, k, b, m)
    loigiai = (
        '- Trên tia $Ox$ có $%d$ điểm (khác $O$). Vì điểm $A$ nằm giữa $O$ và $%d$ điểm khác nên có $%d + 1 = %d$ điểm (gồm $A$ và $%d$ điểm nằm phía ngoài $A$) không nằm giữa $O$ và $A$. Do đó số điểm nằm giữa $O$ và $A$ là: $%d - %d = %d$ (điểm).\\\\\n'
        '- Tương tự, trên tia $Oy$ có $%d$ điểm (khác $O$) và điểm $B$ nằm giữa $O$ và $%d$ điểm khác, nên số điểm nằm giữa $O$ và $B$ là: $%d - (%d + 1) = %d$ (điểm).\\\\\n'
        '- Ngoài ra điểm $O$ cũng nằm giữa $A$ và $B$.\\\\\n'
        'Vậy giữa hai điểm $A$ và $B$ có tất cả: $%d + %d + 1 = %d$ (điểm).'
    ) % (a, k, k, k + 1, k, a, k + 1, between_oa, b, m, b, m, between_ob, between_oa, between_ob, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
