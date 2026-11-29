import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational, expand, simplify, integrate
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
import re
from math import degrees
from sympy import simplify, collect
from itertools import combinations
import itertools
import time
from datetime import datetime, timedelta


def bt_dang1_p2_b5_c9_hh8(self):
    # Dang 1: Khai niem hinh dong dang va hinh dong dang phoi canh
    k_den = random.choice([2, 3, 4, 5])
    goc_thoi = random.choice([45, 50, 60, 70, 80])
    goc_sai_1 = random.choice([50, 60, 70])
    goc_sai_2 = random.choice([80, 100, 110])
    while goc_sai_1 + goc_sai_2 == 180 or goc_sai_1 == goc_sai_2:
        goc_sai_2 = random.choice([80, 100, 110])

    noidungcauhoi = "Trong hình học phẳng, xét các phát biểu sau về hình đồng dạng và hình đồng dạng phối cảnh:"

    nb_da_1_d = "\\True Hai hình bằng nhau bất kì luôn là hai hình đồng dạng với tỉ số đồng dạng bằng $1$"
    nb_da_1_s = "Hai hình bằng nhau bất kì luôn là hai hình đồng dạng phối cảnh với nhau"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Theo định nghĩa, hình $\\mathscr{H}'$ được gọi là đồng dạng với hình $\\mathscr{H}$ nếu nó bằng $\\mathscr{H}$ hoặc bằng một hình phóng to hay thu nhỏ của $\\mathscr{H}$. Do đó hai hình bằng nhau luôn đồng dạng với tỉ số $k = 1$. Vậy phát biểu đúng."
    loigiai_nb_1_s = "Hai hình bằng nhau ở vị trí bất kì chưa chắc có các đường thẳng nối các điểm tương ứng đồng quy tại một điểm nên không nhất thiết là hai hình đồng dạng phối cảnh. Vậy phát biểu sai."

    th_da_1_d = "\\True Nếu hình $\\mathscr{H}_1$ đồng dạng phối cảnh với hình $\\mathscr{H}_2$ theo tỉ số $k = \\dfrac{1}{%s}$ thì hình $\\mathscr{H}_2$ đồng dạng phối cảnh với hình $\\mathscr{H}_1$ theo tỉ số $k' = %s$" % (k_den, k_den)
    th_da_1_s = "Nếu hình $\\mathscr{H}_1$ đồng dạng phối cảnh với hình $\\mathscr{H}_2$ theo tỉ số $k = \\dfrac{1}{%s}$ thì hình $\\mathscr{H}_2$ đồng dạng phối cảnh với hình $\\mathscr{H}_1$ theo tỉ số $k' = \\dfrac{1}{%s}$" % (k_den, k_den)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Vì $\\mathscr{H}_1$ đồng dạng phối cảnh với $\\mathscr{H}_2$ theo tỉ số $k = \\dfrac{OA_1}{OA_2} = \\dfrac{1}{%s}$ nên $\\dfrac{OA_2}{OA_1} = %s$. Vậy $\\mathscr{H}_2$ đồng dạng phối cảnh với $\\mathscr{H}_1$ theo tỉ số $k' = %s$. Phát biểu đúng." % (k_den, k_den, k_den)
    loigiai_th_1_s = "Vì $\\dfrac{OA_1}{OA_2} = \\dfrac{1}{%s}$ nên tỉ số nghịch đảo phải là $\\dfrac{OA_2}{OA_1} = %s$, không phải $\\dfrac{1}{%s}$. Vậy phát biểu sai." % (k_den, k_den, k_den)

    vd_da_1_d = "\\True Hai hình thoi bất kì đều có một góc bằng $%s^\\circ$ thì luôn đồng dạng với nhau" % goc_thoi
    vd_da_1_s = "Hai hình thoi bất kì lần lượt có một góc bằng $%s^\\circ$ và $%s^\\circ$ thì luôn đồng dạng với nhau" % (goc_sai_1, goc_sai_2)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Hai hình thoi đều có một góc bằng $%s^\\circ$ thì các góc tương ứng của chúng đều bằng nhau (cùng bằng $%s^\\circ$ và $%s^\\circ$), đồng thời tỉ số các cạnh tương ứng luôn bằng nhau vì mỗi hình thoi có bốn cạnh bằng nhau. Do đó hình này là hình phóng to hoặc thu nhỏ của hình kia. Vậy phát biểu đúng." % (goc_thoi, goc_thoi, 180 - goc_thoi)
    loigiai_vd_1_s = "Hình thoi thứ nhất có các góc là $%s^\\circ$ và $%s^\\circ$, trong khi hình thoi thứ hai có các góc là $%s^\\circ$ và $%s^\\circ$. Các góc tương ứng không bằng nhau nên hai hình không đồng dạng. Vậy phát biểu sai." % (goc_sai_1, 180 - goc_sai_1, goc_sai_2, 180 - goc_sai_2)

    vdc_da_1_d = "\\True Hai đa giác đều có cùng số cạnh bất kì luôn là hai hình đồng dạng với nhau"
    vdc_da_1_s = "Hai đa giác đều có cùng số cạnh bất kì luôn là hai hình đồng dạng phối cảnh với nhau"
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Hai đa giác đều có cùng số cạnh $n$ có tất cả các góc bằng nhau và tỉ số các cạnh tương ứng không đổi nên luôn đồng dạng với nhau. Vậy phát biểu đúng."
    loigiai_vdc_1_s = "Hai đa giác đều có cùng số cạnh đặt ở vị trí bất kì thì đồng dạng với nhau nhưng các đường thẳng nối đỉnh tương ứng chưa chắc đồng quy nên không nhất thiết đồng dạng phối cảnh. Vậy phát biểu sai."

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    loigiai_nb_1 = loigiai_nb_1_d if '\\True' in nb_da_1 else loigiai_nb_1_s
    loigiai_th_1 = loigiai_th_1_d if '\\True' in th_da_1 else loigiai_th_1_s
    loigiai_vd_1 = loigiai_vd_1_d if '\\True' in vd_da_1 else loigiai_vd_1_s
    loigiai_vdc_1 = loigiai_vdc_1_d if '\\True' in vdc_da_1 else loigiai_vdc_1_s

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, [loigiai_nb_1]))
    combined_th = list(zip(list_th_1, [loigiai_th_1]))
    combined_vd = list(zip(list_vd_1, [loigiai_vd_1]))
    combined_vdc = list(zip(list_vdc_1, [loigiai_vdc_1]))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
