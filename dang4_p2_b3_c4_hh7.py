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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang4_p2_b3_c4_hh7(self):
    # Dạng 4: Bài toán tổng hợp cộng đoạn thẳng, góc chung và góc kề bù
    oa = random.choice([4, 5, 6])
    ac = random.choice([3, 4, 5])
    oc = oa + ac
    oc_sai = oc + 2

    tikz_hinh = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (O) at (0,0);'
        '\\coordinate (x) at (5.2,2.2);'
        '\\coordinate (y) at (5.2,-2.2);'
        '\\coordinate (A) at (2.2,0.93);'
        '\\coordinate (C) at (4.2,1.78);'
        '\\coordinate (B) at (2.2,-0.93);'
        '\\coordinate (D) at (4.2,-1.78);'
        '\\coordinate (E) at (2.86,0);'
        '\\draw[line width=1pt] (O)--(x) node[above right] {$x$};'
        '\\draw[line width=1pt] (O)--(y) node[below right] {$y$};'
        '\\draw[line width=1pt] (A)--(D) (B)--(C);'
        '\\fill (O) circle (1pt) node[left] {$O$};'
        '\\fill (A) circle (1pt) node[above left] {$A$};'
        '\\fill (C) circle (1pt) node[above left] {$C$};'
        '\\fill (B) circle (1pt) node[below left] {$B$};'
        '\\fill (D) circle (1pt) node[below left] {$D$};'
        '\\fill (E) circle (1pt) node[right] {$E$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho góc $xOy$ nhọn. Trên tia $Ox$ lấy hai điểm $A, C$ sao cho $A$ nằm giữa $O$ và $C$. Trên tia $Oy$ lấy hai điểm $B, D$ sao cho $B$ nằm giữa $O$ và $D$. Biết $OA = OB = %s\\text{ cm}$ và $AC = BD = %s\\text{ cm}$. Gọi $E$ là giao điểm của $AD$ và $BC$.%s'
        % (oa, ac, tikz_hinh)
    )

    # Ý 1 (Nhận biết)
    nb_da_1_d = '\\True Độ dài đoạn thẳng $OC$ bằng độ dài đoạn thẳng $OD$ và cùng bằng $%s\\text{ cm}$' % oc
    nb_da_1_s = 'Độ dài đoạn thẳng $OC$ bằng độ dài đoạn thẳng $OD$ và cùng bằng $%s\\text{ cm}$' % oc_sai
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Vì $A$ nằm giữa $O$ và $C$ nên $OC = OA + AC = %s + %s = %s\\text{ cm}$.\\\\ '
        'Vì $B$ nằm giữa $O$ và $D$ nên $OD = OB + BD = %s + %s = %s\\text{ cm}$. Vậy $OC = OD = %s\\text{ cm}$.'
        % (oa, ac, oc, oa, ac, oc, oc)
    )
    list_nb_2 = [loigiai_nb_1]

    # Ý 2 (Thông hiểu)
    th_da_1_d = '\\True $\\triangle OAD = \\triangle OBC$ theo trường hợp cạnh - góc - cạnh'
    th_da_1_s = '$\\triangle OAD = \\triangle OBC$ theo trường hợp góc - cạnh - góc'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Xét $\\triangle OAD$ và $\\triangle OBC$ có $OA = OB$, $\\widehat{O}$ là góc chung, $OD = OC$.\\\\ '
        'Do đó $\\triangle OAD = \\triangle OBC$ (c.g.c).'
    )
    list_th_2 = [loigiai_th_1]

    # Ý 3 (Vận dụng)
    vd_da_1_d = '\\True $\\widehat{OAD} = \\widehat{OBC}$ và $AD = BC$'
    vd_da_1_s = '$\\widehat{OAD} = \\widehat{OCB}$ và $AD = BD$'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Từ $\\triangle OAD = \\triangle OBC$ (c.g.c) suy ra $\\widehat{OAD} = \\widehat{OBC}$ (hai góc tương ứng) và $AD = BC$ (hai cạnh tương ứng).'
    )
    list_vd_2 = [loigiai_vd_1]

    # Ý 4 (Vận dụng cao)
    vdc_da_1_d = '\\True $\\triangle EAC = \\triangle EBD$ theo trường hợp góc - cạnh - góc'
    vdc_da_1_s = '$\\triangle EAC = \\triangle EBD$ theo trường hợp cạnh - góc - cạnh'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Ta có $\\widehat{EAC} + \\widehat{OAD} = 180^\\circ$ (hai góc kề bù) và $\\widehat{EBD} + \\widehat{OBC} = 180^\\circ$ (hai góc kề bù).\\\\ '
        'Mà $\\widehat{OAD} = \\widehat{OBC}$ nên $\\widehat{EAC} = \\widehat{EBD}$.\\\\ '
        'Mặt khác từ $\\triangle OAD = \\triangle OBC$ ta có $\\widehat{ECA} = \\widehat{EDB}$ (tức $\\widehat{OCB} = \\widehat{ODA}$).\\\\ '
        'Xét $\\triangle EAC$ và $\\triangle EBD$ có $\\widehat{EAC} = \\widehat{EBD}$, $AC = BD$, $\\widehat{ECA} = \\widehat{EDB}$. Vậy $\\triangle EAC = \\triangle EBD$ (g.c.g).'
    )
    list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)

        if 1 <= true_count <= 3:
            break

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
