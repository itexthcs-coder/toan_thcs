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

def bt_dang9_p2_b2_c4_hh7(self):
    # Dạng 9: Tính góc trong tứ giác có các cạnh đối bằng nhau (MN = PQ, MQ = NP)
    while True:
        goc_NMQ = random.randint(95, 120)
        goc_MQN = random.randint(25, 40)
        goc_MNQ = 180 - goc_NMQ - goc_MQN
        if 25 <= goc_MNQ <= 55 and goc_MNQ != goc_MQN:
            break
    goc_MNP = goc_MNQ + goc_MQN

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (Q) at (0,0);\n"
        "\\coordinate (P) at (3.6,0);\n"
        "\\coordinate (M) at (1.0,2.0);\n"
        "\\coordinate (N) at (4.6,2.0);\n"
        "\\draw[line width=1pt] (Q)--(P)--(N)--(M)--cycle (Q)--(N);\n"
        "\\fill (Q) circle (1pt) node[below left] {$Q$};\n"
        "\\fill (P) circle (1pt) node[below right] {$P$};\n"
        "\\fill (M) circle (1pt) node[above left] {$M$};\n"
        "\\fill (N) circle (1pt) node[above right] {$N$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho tứ giác $MNPQ$ có $MN = PQ$ và $MQ = NP$ (như hình vẽ). Biết $\\widehat{NMQ} = %s^\\circ$ và $\\widehat{MQN} = %s^\\circ$. %s"
        % (goc_NMQ, goc_MQN, tikz)
    )

    nb_da_1_d = "\\True $\\Delta MNQ = \\Delta PQN$ theo trường hợp cạnh - cạnh - cạnh"
    nb_da_1_s = "$\\Delta MNQ = \\Delta NPQ$ theo trường hợp cạnh - cạnh - cạnh"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        "Xét $\\Delta MNQ$ và $\\Delta PQN$ có: $MN = PQ$ (giả thiết), $MQ = PN$ (giả thiết), $NQ$ là cạnh chung.\\\\ "
        "Vậy $\\Delta MNQ = \\Delta PQN$ (c.c.c)."
    )

    th_da_1_d = "\\True Số đo góc $\\widehat{MNQ}$ bằng $%s^\\circ$" % goc_MNQ
    th_da_1_s = "Số đo góc $\\widehat{MNQ}$ bằng $%s^\\circ$" % (goc_MNQ + 10)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        "Xét $\\Delta MNQ$ có $\\widehat{MNQ} = 180^\\circ - \\widehat{NMQ} - \\widehat{MQN} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ$."
        % (goc_NMQ, goc_MQN, goc_MNQ)
    )

    vd_da_1_d = "\\True Số đo góc $\\widehat{PQN}$ bằng $%s^\\circ$" % goc_MNQ
    vd_da_1_s = "Số đo góc $\\widehat{PQN}$ bằng $%s^\\circ$" % goc_MQN
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = "Vì $\\Delta MNQ = \\Delta PQN$ nên $\\widehat{PQN} = \\widehat{MNQ} = %s^\\circ$ (hai góc tương ứng)." % goc_MNQ

    vdc_da_1_d = "\\True Số đo góc $\\widehat{MNP}$ bằng $%s^\\circ$" % goc_MNP
    vdc_da_1_s = "Số đo góc $\\widehat{MNP}$ bằng $%s^\\circ$" % (2 * goc_MNQ)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        "Vì $\\Delta MNQ = \\Delta PQN$ nên $\\widehat{PNQ} = \\widehat{MQN} = %s^\\circ$.\\\\ "
        "Tia $NQ$ nằm giữa hai tia $NM$ và $NP$ nên $\\widehat{MNP} = \\widehat{MNQ} + \\widehat{PNQ} = %s^\\circ + %s^\\circ = %s^\\circ$."
        % (goc_MQN, goc_MNQ, goc_MQN, goc_MNP)
    )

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
