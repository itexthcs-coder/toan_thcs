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

def bt_dang1_p3_b1_c8_hh6(self):
    n = random.choice([7, 8, 9, 10, 11, 12])
    c_all = int(sp.binomial(n, 2))
    ans = int(sp.binomial(n, 2) - 2 * (sp.binomial(3, 2) - 1))
    kq_str = str(ans)
    noidungcauhoi = ('Cho $%d$ điểm phân biệt, trong đó có hai bộ ba điểm thẳng hàng nằm trên hai đường thẳng phân biệt và không có điểm nào chung giữa hai bộ đó; ngoài ra không có ba điểm nào khác thẳng hàng. Hỏi vẽ được tất cả bao nhiêu đường thẳng phân biệt đi qua ít nhất hai trong $%d$ điểm đã cho?' % (n, n))
    loigiai = (
        'Nếu không có ba điểm nào thẳng hàng thì qua $%d$ điểm vẽ được: $\\dfrac{%d \\cdot %d}{2} = %d$ (đường thẳng).\\\\\n'
        'Mỗi bộ ba điểm thẳng hàng chỉ tạo ra $1$ đường thẳng thay vì $\\dfrac{3 \\cdot 2}{2} = 3$ đường thẳng, nên mỗi bộ làm giảm đi $3 - 1 = 2$ đường thẳng.\\\\\n'
        'Vì hai bộ ba điểm thẳng hàng không có điểm chung nên số đường thẳng bị giảm đi tổng cộng là $2 \\cdot 2 = 4$ (đường thẳng).\\\\\n'
        'Vậy số đường thẳng phân biệt vẽ được là: $%d - 4 = %d$ (đường thẳng).'
    ) % (n, n, n - 1, c_all, c_all, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
