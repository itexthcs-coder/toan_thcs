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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang18_p2_b2_c3_hh7(self):
    # Dạng 18: Ứng dụng thực tế - Kỹ thuật cắt may trên vải kẻ sọc (Vận dụng)
    goc_tu = random.choice([125, 130, 135, 140, 145])
    goc_nhon = 180 - goc_tu

    tikz = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\draw[line width=1pt] (0,2.4)--(5.5,2.4) node[right] {Sọc $1$};'
        '\\draw[line width=1pt] (0,1.2)--(5.5,1.2) node[right] {Sọc $2$};'
        '\\draw[line width=1pt] (0,0)--(5.5,0) node[right] {Sọc $3$};'
        '\\draw[line width=1pt, dashed] (1.2,3.1)--(4.2,-0.7) node[below right] {Đường phấn $1$};'
        '\\fill (1.75,2.4) circle (1pt);'
        '\\fill (2.7,1.2) circle (1pt);'
        '\\fill (3.65,0) circle (1pt);'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Trên một tấm vải kẻ sọc có các đường sọc thẳng song song với nhau như hình vẽ, một nhà thiết kế vạch một đường phấn thẳng thứ nhất xiên qua các đường sọc để cắt dải ruy băng. Đường phấn cắt đường sọc thứ nhất tạo thành một góc tù bằng $%s^\\circ$. %s'''
        % (goc_tu, tikz)
    )

    nb_da_1_d = '\\True Góc nhọn kề bù với góc $%s^\\circ$ trên đường sọc thứ nhất có số đo bằng $%s^\\circ$' % (goc_tu, goc_nhon)
    nb_da_1_s = 'Góc nhọn kề bù với góc $%s^\\circ$ trên đường sọc thứ nhất có số đo bằng $%s^\\circ$' % (goc_tu, goc_nhon + 10)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Hai góc kề bù có tổng bằng $180^\\circ$ nên góc nhọn kề bù với góc $%s^\\circ$ có số đo là $180^\\circ - %s^\\circ = %s^\\circ$.'''
        % (goc_tu, goc_tu, goc_nhon)
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Đường phấn cắt đường sọc thứ ba tạo thành góc đồng vị với góc tù ở đường sọc thứ nhất có số đo bằng $%s^\\circ$' % (goc_tu)
    th_da_1_s = 'Đường phấn cắt đường sọc thứ ba tạo thành góc đồng vị với góc tù ở đường sọc thứ nhất có số đo bằng $%s^\\circ$' % (goc_nhon)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Vì các đường sọc trên tấm vải song song với nhau nên các góc ở vị trí đồng vị bằng nhau và cùng bằng $%s^\\circ$.'''
        % (goc_tu)
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Hai góc trong cùng phía nằm giữa đường sọc thứ nhất và đường sọc thứ hai trên cùng một phía đường phấn có một góc bằng $%s^\\circ$ và một góc bằng $%s^\\circ$' % (goc_tu, goc_nhon)
    vd_da_1_s = 'Hai góc trong cùng phía nằm giữa đường sọc thứ nhất và đường sọc thứ hai trên cùng một phía đường phấn đều bằng $%s^\\circ$' % (goc_tu)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Hai đường sọc song song nên hai góc trong cùng phía bù nhau: một góc tù bằng $%s^\\circ$ và một góc nhọn bằng $%s^\\circ$ (tổng bằng $180^\\circ$).'''
        % (goc_tu, goc_nhon)
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Nếu nhà thiết kế vạch đường phấn thứ hai tạo với đường sọc thứ nhất góc so le trong bằng $%s^\\circ$ (cùng chiều nghiêng) thì hai đường phấn sẽ song song với nhau' % (goc_nhon)
    vdc_da_1_s = 'Nếu nhà thiết kế vạch đường phấn thứ hai tạo với đường sọc thứ nhất góc so le trong bằng $%s^\\circ$ thì hai đường phấn sẽ song song với nhau' % (goc_tu)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Đường phấn thứ nhất tạo với đường sọc thứ nhất góc nhọn $%s^\\circ$. Nếu đường phấn thứ hai tạo với đường sọc thứ nhất góc so le trong (cùng chiều nghiêng) cũng bằng $%s^\\circ$ thì theo dấu hiệu nhận biết hai đường thẳng song song, hai đường phấn song song với nhau.'''
        % (goc_nhon, goc_nhon)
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

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn\n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{\n'
               '\\begin{enumEX}[a)]{1}\n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
