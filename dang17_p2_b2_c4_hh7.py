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

def bt_dang17_p2_b2_c4_hh7(self):
    # Dạng 17: Ứng dụng thực tế - Dụng cụ tìm tia phân giác góc gỗ của thợ mộc
    oa = random.choice([18, 20, 22])
    am = random.choice([12, 14, 15])
    goc_xOy = random.choice([70, 80, 90, 100])
    goc_AOM = goc_xOy // 2

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (O) at (0,0);\n"
        "\\coordinate (A) at (2.2,0);\n"
        "\\coordinate (B) at (1.1,1.9);\n"
        "\\coordinate (M) at (2.8,1.6);\n"
        "\\draw[line width=1pt, ->] (0,0)--(3.8,0) node[right] {$x$};\n"
        "\\draw[line width=1pt, ->] (0,0)--(1.9,3.3) node[above] {$y$};\n"
        "\\draw[line width=1pt] (A)--(M)--(B) (O)--(M);\n"
        "\\fill (O) circle (1pt) node[below left] {$O$};\n"
        "\\fill (A) circle (1pt) node[below] {$A$};\n"
        "\\fill (B) circle (1pt) node[left] {$B$};\n"
        "\\fill (M) circle (1pt) node[right] {$M$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Một bác thợ mộc chế tạo dụng cụ tìm đường phân giác của một góc gỗ bằng cách ghép $4$ thanh gỗ thẳng tạo thành tứ giác $OAMB$ có khớp xoay linh hoạt ở các đỉnh sao cho $OA = OB = %s\\text{ cm}$ và $AM = BM = %s\\text{ cm}$. Khi đặt hai cạnh $OA, OB$ áp sát vào hai cạnh của một góc gỗ $xOy$ có số đo $%s^\\circ$, bác vạch đường thẳng đi qua $O$ và $M$. %s"
        % (oa, am, goc_xOy, tikz)
    )

    nb_da_1_d = "\\True Khi đặt thước vào góc gỗ, ta luôn có $\\Delta OAM = \\Delta OBM$ (c.c.c)"
    nb_da_1_s = "Khi đặt thước vào góc gỗ, ta có $\\Delta OAM = \\Delta BOM$ (c.c.c)"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        "Xét $\\Delta OAM$ và $\\Delta OBM$ có: $OA = OB = %s\\text{ cm}$, $AM = BM = %s\\text{ cm}$, $OM$ là cạnh chung.\\\\ "
        "Vậy $\\Delta OAM = \\Delta OBM$ (c.c.c)."
        % (oa, am)
    )

    th_da_1_d = "\\True Đường vạch $OM$ luôn chia góc gỗ $xOy$ thành hai góc bằng nhau"
    th_da_1_s = "Đường vạch $OM$ chỉ chia đôi góc $xOy$ khi $xOy$ là góc vuông"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = "Vì $\\Delta OAM = \\Delta OBM$ nên $\\widehat{AOM} = \\widehat{BOM}$. Mặt khác tia $OM$ nằm giữa hai tia $Ox$ và $Oy$ nên $OM$ là tia phân giác của góc $xOy$."

    vd_da_1_d = "\\True Với góc gỗ $\\widehat{xOy} = %s^\\circ$, số đo góc $\\widehat{AOM}$ bằng $%s^\\circ$" % (goc_xOy, goc_AOM)
    vd_da_1_s = "Với góc gỗ $\\widehat{xOy} = %s^\\circ$, số đo góc $\\widehat{AOM}$ bằng $%s^\\circ$" % (goc_xOy, goc_xOy)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = "Vì $OM$ là tia phân giác của góc $xOy$ nên $\\widehat{AOM} = \\dfrac{\\widehat{xOy}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$." % (goc_xOy, goc_AOM)

    vdc_da_1_d = "\\True Dụng cụ này không còn chia đôi chính xác góc $xOy$ nếu bác thợ mộc thay thanh $BM$ bằng thanh dài $%s\\text{ cm}$" % (am + 3)
    vdc_da_1_s = "Dụng cụ này vẫn chia đôi chính xác góc $xOy$ nếu bác thợ mộc thay thanh $BM$ bằng thanh dài $%s\\text{ cm}$" % (am + 3)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = "Khi $BM = %s\\text{ cm} \\neq AM$, hai tam giác $OAM$ và $OBM$ không bằng nhau nên $\\widehat{AOM} \\neq \\widehat{BOM}$." % (am + 3)

    def count_true_answers(answers):
        return sum("\\True" in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
    combined_th = list(zip([th_da_1], [loigiai_th_1]))
    combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
    combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n"
        + str(noidungcauhoi) + "\n"
        "\\choiceTFn \n"
        "{" + str(shuffled_answers_nb[0]) + "}\n"
        "{" + str(shuffled_answers_th[0]) + "}\n"
        "{" + str(shuffled_answers_vd[0]) + "}\n"
        "{" + str(shuffled_answers_vdc[0]) + "}\n"
        "\\loigiai{ \n"
        "\\begin{enumEX}[a)]{1} \n"
        "\\item " + str(shuffled_solutions_nb[0]) + "\n"
        "\\item " + str(shuffled_solutions_th[0]) + "\n"
        "\\item " + str(shuffled_solutions_vd[0]) + "\n"
        "\\item " + str(shuffled_solutions_vdc[0]) + "\n"
        "\\end{enumEX}} \n"
        "\\end{ex}\n \\end{minipage}\n\n"
    )
    return content
