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
def bt_dang11_p3_b2_c8_hh6(self):
    a = random.choice([2, 3, 4, 5])
    b = random.choice([2, 3, 4, 5])
    c = random.choice([2, 3, 4])
    d = random.choice([2, 3, 4])
    n1 = a + b + 1
    n2 = c + d + 1
    c1 = int(sp.binomial(n1, 3))
    c2 = int(sp.binomial(n2, 3))
    ans = c1 + c2
    kq_str = str(ans)
    noidungcauhoi = (
        'Cho hai đường thẳng $xy$ và $zt$ cắt nhau tại điểm $O$. '
        'Trên các tia $Ox, Oy, Oz, Ot$ (không kể điểm $O$) lần lượt lấy $%d, %d, %d, %d$ điểm phân biệt. '
        'Biết rằng ngoài các điểm trên $xy$ và $zt$, không có ba điểm nào khác thẳng hàng. '
        'Hỏi trong các điểm đã đánh dấu trên hình (kể cả điểm $O$), có tất cả bao nhiêu bộ ba điểm thẳng hàng (không phân biệt thứ tự)?'
    ) % (a, b, c, d)
    loigiai = (
        '- Trên đường thẳng $xy$ có $%d + %d + 1 = %d$ điểm phân biệt (kể cả điểm $O$), tạo thành: $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba điểm thẳng hàng).\\\\\n'
        '- Trên đường thẳng $zt$ có $%d + %d + 1 = %d$ điểm phân biệt (kể cả điểm $O$), tạo thành: $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba điểm thẳng hàng).\\\\\n'
        'Vì ngoài hai đường thẳng $xy$ và $zt$ không có ba điểm nào khác thẳng hàng nên tổng số bộ ba điểm thẳng hàng trên hình là: $%d + %d = %d$ (bộ ba).'
    ) % (a, b, n1, n1, n1 - 1, n1 - 2, c1, c, d, n2, n2, n2 - 1, n2 - 2, c2, c1, c2, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
