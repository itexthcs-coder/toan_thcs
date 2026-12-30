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
def bt_dang15_p3_b2_c8_hh6(self):
    b = random.choice([2, 3, 4, 5])
    k = random.choice([2, 3, 4])
    a = k * b
    sum_xy = a + b
    c = random.choice([3, 4, 5, 6])
    d1 = random.choice([2, 3, 4, 5])
    ans = a * b + c * d1
    kq_str = str(ans)
    noidungcauhoi = (
        'Cho hai đường thẳng $xy$ và $zt$ cắt nhau tại điểm $O$. Trên đường thẳng $xy$ lấy $%d$ điểm khác $O$ sao cho số điểm nằm trên tia $Ox$ gấp $%d$ lần số điểm nằm trên tia $Oy$. '
        'Trên tia $Oz$ lấy $%d$ điểm khác $O$ và trên tia $Ot$ lấy $%d$ điểm khác $O$. '
        'Hỏi trong các điểm vừa lấy trên hai đường thẳng đó, có tất cả bao nhiêu cặp hai điểm phân biệt mà điểm $O$ nằm giữa chúng?'
    ) % (sum_xy, k, c, d1)
    loigiai = (
        'Trên đường thẳng $xy$: Vì số điểm trên tia $Ox$ gấp $%d$ lần số điểm trên tia $Oy$ và tổng số điểm (khác $O$) là $%d$, nên số điểm trên tia $Oy$ là $\\dfrac{%d}{%d + 1} = %d$ (điểm) và số điểm trên tia $Ox$ là $%d \\cdot %d = %d$ (điểm).\\\\\n'
        'Điểm $O$ nằm giữa hai điểm khi và chỉ khi hai điểm đó nằm trên hai tia đối nhau gốc $O$:\\\\\n'
        '- Trên đường thẳng $xy$, số cặp điểm mà $O$ nằm giữa là: $%d \\cdot %d = %d$ (cặp).\\\\\n'
        '- Trên đường thẳng $zt$, số cặp điểm mà $O$ nằm giữa là: $%d \\cdot %d = %d$ (cặp).\\\\\n'
        'Vậy tổng số cặp hai điểm thỏa mãn là: $%d + %d = %d$ (cặp).'
    ) % (k, sum_xy, sum_xy, k, b, b, k, a, a, b, a * b, c, d1, c * d1, a * b, c * d1, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
