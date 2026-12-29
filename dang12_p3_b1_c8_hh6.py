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

def bt_dang12_p3_b1_c8_hh6(self):
    n = random.choice([4, 5, 6, 7])
    k_lines = int(sp.binomial(n, 2))
    c_k = int(sp.binomial(k_lines, 2))
    loss_per_pt = int(sp.binomial(n - 1, 2))
    ans = c_k - n * loss_per_pt
    kq_str = str(ans)
    noidungcauhoi = ('Cho $%d$ điểm phân biệt, trong đó không có ba điểm nào thẳng hàng. Vẽ tất cả các đường thẳng đi qua từng cặp điểm trong $%d$ điểm đã cho. Biết rằng không có hai đường thẳng nào song song với nhau và ngoài $%d$ điểm ban đầu thì không có ba đường thẳng nào cùng đi qua một điểm mới. Hỏi các đường thẳng vừa vẽ tạo ra bao nhiêu giao điểm mới (không tính $%d$ điểm ban đầu)?' % (n, n, n, n))
    loigiai = (
        'Số đường thẳng vẽ được qua từng cặp điểm trong $%d$ điểm là: $k = \\dfrac{%d \\cdot %d}{2} = %d$ (đường thẳng).\\\\\n'
        'Vì không có cặp đường thẳng nào song song nên số cặp đường thẳng cắt nhau là: $\\dfrac{%d \\cdot %d}{2} = %d$ (cặp).\\\\\n'
        'Tại mỗi điểm trong $%d$ điểm ban đầu có đúng $%d - 1 = %d$ đường thẳng cùng đi qua, nên có $\\dfrac{%d \\cdot %d}{2} = %d$ cặp đường thẳng cắt nhau tại ngay điểm đó.\\\\\n'
        'Với cả $%d$ điểm ban đầu có $%d \\cdot %d = %d$ cặp đường thẳng cắt nhau tại $%d$ điểm cũ.\\\\\n'
        'Vì ngoài $%d$ điểm ban đầu không có ba đường thẳng nào đồng quy nên số giao điểm mới tạo thành là: $%d - %d = %d$ (giao điểm).'
    ) % (n, n, n - 1, k_lines, k_lines, k_lines - 1, c_k, n, n, n - 1, n - 1, n - 2, loss_per_pt, n, n, loss_per_pt, n * loss_per_pt, n, n, c_k, n * loss_per_pt, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
