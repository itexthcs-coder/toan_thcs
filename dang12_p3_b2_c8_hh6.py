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
def bt_dang12_p3_b2_c8_hh6(self):
    n = random.choice([10, 12, 14, 15, 16, 18, 20])
    u = random.randint(1, 4)
    v = random.randint(1, 4)
    q = u + 1
    p = n - v
    ans = n - u - v
    kq_str = str(ans)
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy $%d$ điểm phân biệt $A_1, A_2, \\dots, A_{%d}$ xếp theo thứ tự từ phía $x$ sang phía $y$. '
        'Chọn hai điểm $P$ và $Q$ trong $%d$ điểm đó sao cho: có đúng $%d$ điểm nằm khác phía với $A_{%d}$ đối với điểm $P$, và có đúng $%d$ điểm nằm khác phía với $A_1$ đối với điểm $Q$. '
        'Hỏi trong $%d$ điểm đã cho, có tất cả bao nhiêu điểm vừa nằm trên tia $Py$ vừa nằm trên tia $Qx$?'
    ) % (n, n, n, u, n, v, n)
    loigiai = (
        'Theo thứ tự từ phía $x$ sang phía $y$ là $A_1, A_2, \\dots, A_{%d}$:\\\\\n'
        '- Những điểm nằm khác phía với $A_{%d}$ đối với $P$ là các điểm đứng bên trái $P$. Vì có đúng $%d$ điểm như vậy nên $P$ chính là điểm $A_{%d}$. Tia $Py$ gồm điểm $P$ ($A_{%d}$) và tất cả các điểm đứng bên phải nó (từ $A_{%d}$ đến $A_{%d}$).\\\\\n'
        '- Những điểm nằm khác phía với $A_1$ đối với $Q$ là các điểm đứng bên phải $Q$. Vì có đúng $%d$ điểm như vậy nên $Q$ chính là điểm $A_{%d}$. Tia $Qx$ gồm điểm $Q$ ($A_{%d}$) và tất cả các điểm đứng bên trái nó (từ $A_1$ đến $A_{%d}$).\\\\\n'
        'Vậy các điểm vừa nằm trên tia $Py$ vừa nằm trên tia $Qx$ chính là các điểm từ $A_{%d}$ đến $A_{%d}$ (kể cả hai điểm đó).\\\\\n'
        'Số điểm thỏa mãn là: $%d - %d + 1 = %d$ (điểm).'
    ) % (n, n, u, q, q, q, n, v, p, p, p, q, p, p, q, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
